"""The BigQuery side of load_raw, against an in-memory fake client: what gets created, loaded,
labelled and audited, and when a load is rejected."""

import datetime as dt
import json
from pathlib import Path
from types import SimpleNamespace

import pytest
from google.api_core.exceptions import NotFound

from pipeline import load_raw, replay
from pipeline.contracts import RAW_TABLES

SOURCES = {name: f"{i:064x}" for i, name in enumerate(replay.CHANGE_TABLES, 1)}


class Job:
    def __init__(self, output_rows=0):
        self.output_rows = output_rows

    def result(self):
        return self


class FakeBigQuery:
    """Just enough of google.cloud.bigquery.Client for load_raw."""

    project = "p"

    def __init__(self, tables=None, datasets=()):
        self.tables = dict(tables or {})  # "dataset.name" -> SimpleNamespace
        self.datasets = set(datasets)
        self.loads = []  # (destination, bytes, job_config)
        self.updates = []
        self.short_load = False

    def _key(self, ref):
        return ".".join(str(ref).split(".")[-2:])

    def get_table(self, ref):
        try:
            return self.tables[self._key(ref)]
        except KeyError:
            raise NotFound(str(ref)) from None

    def delete_table(self, ref, not_found_ok=False):
        self.tables.pop(self._key(ref), None)

    def create_table(self, table):
        self.tables[f"{table.dataset_id}.{table.table_id}"] = table

    def update_table(self, table, fields):
        self.updates.append(tuple(fields))

    def load_table_from_file(self, f, destination, job_config=None):
        data = f.read()
        self.loads.append((destination, data, job_config))
        records = max(data.decode().count("\n") - 1, 0)
        if "$" not in destination:  # a whole reference table
            self.tables[self._key(destination)] = SimpleNamespace(
                num_rows=records - (1 if self.short_load else 0), description="", labels={}, expires=None
            )
        return Job(records - (1 if self.short_load else 0))

    def get_dataset(self, ref):
        if ref.split(".")[-1] not in self.datasets:
            raise NotFound(ref)

    def create_dataset(self, ds):
        self.datasets.add(ds.dataset_id)


def change_table(cycle=0, batch=None, source="", layout=load_raw.LAYOUT):
    labels = {"replay_cycle": str(cycle), "source_sha256_16": source[:16], "layout": layout}
    if batch is not None:
        labels["replay_batch"] = str(batch)
    return SimpleNamespace(labels=labels)


def test_stored_hashes_read_the_full_hash_from_each_description():
    first = next(t for t in RAW_TABLES if t.name not in replay.CHANGE_TABLES)
    client = FakeBigQuery({f"raw.{first.name}": SimpleNamespace(description=f"x sha256={'a' * 64} y")})
    assert load_raw.stored_hashes(client, "raw") == {first.name: "a" * 64}


def test_change_states_read_cycle_batch_source_and_layout_from_labels():
    client = FakeBigQuery({"raw.orders": change_table(1, 41, SOURCES["orders"])})
    states = load_raw.change_states(client, "raw")
    assert states["orders"] == load_raw.ChangeState(True, 1, 41, SOURCES["orders"][:16], load_raw.LAYOUT)
    assert states["order_items"] == load_raw.ChangeState(False)


def test_load_table_labels_the_table_with_its_source_hash(tmp_path):
    t = next(t for t in RAW_TABLES if t.name not in replay.CHANGE_TABLES)
    path = tmp_path / t.file
    path.write_text(",".join(c[0] for c in t.columns) + "\n" + ",".join("1" for _ in t.columns) + "\n")
    client = FakeBigQuery()
    assert load_raw.load_table(client, "raw", t, path, "b" * 64) == 1
    table = client.tables[f"raw.{t.name}"]
    assert table.labels == {"layer": "raw", "source_sha256_16": "b" * 16}
    assert table.description.endswith(f"sha256={'b' * 64}")


def test_load_table_stops_when_bigquery_kept_fewer_rows_than_the_file(tmp_path):
    t = next(t for t in RAW_TABLES if t.name not in replay.CHANGE_TABLES)
    path = tmp_path / t.file
    path.write_text("h\n1\n2\n")
    client = FakeBigQuery()
    client.short_load = True
    with pytest.raises(SystemExit, match="loaded 1 rows, the file has 2 records"):
        load_raw.load_table(client, "raw", t, path, "c" * 64)


def test_a_change_table_is_partitioned_by_batch_and_labelled_with_its_cycle():
    client = FakeBigQuery()
    load_raw.create_change_table(client, "raw", "orders", 2, SOURCES["orders"])
    table = client.tables["raw.orders"]
    assert table.range_partitioning.field == "_batch"
    assert table.labels["replay_cycle"] == "2" and table.labels["layout"] == load_raw.LAYOUT


def orders(n):
    t = next(t for t in RAW_TABLES if t.name == "orders")
    return [{c[0]: f"{c[0]}-{i}" for c in t.columns} for i in range(n)]


def test_load_batch_writes_only_its_partition_and_checks_the_count():
    client = FakeBigQuery()
    assert load_raw.load_batch(client, "raw", "orders", orders(3), 7) == 3
    destination, data, _ = client.loads[0]
    assert destination.endswith("raw.orders$7")
    assert data.decode().splitlines()[0].endswith("_batch,_as_of,_loaded_at")
    assert load_raw.load_batch(client, "raw", "orders", [], 8) == 0 and len(client.loads) == 1
    client.short_load = True
    with pytest.raises(SystemExit, match="orders batch 9: loaded 2 rows, expected 3"):
        load_raw.load_batch(client, "raw", "orders", orders(3), 9)


def test_mark_loaded_keeps_the_other_labels():
    client = FakeBigQuery({"raw.orders": change_table(0, 3)})
    load_raw.mark_loaded(client, "raw", "orders", 5)
    assert client.tables["raw.orders"].labels["replay_batch"] == "5"
    assert client.tables["raw.orders"].labels["replay_cycle"] == "0"


def test_run_replay_resets_and_loads_every_missing_batch(monkeypatch):
    class Snapshot:
        def __init__(self, data_dir, files):
            pass

        def batch(self, b):
            return {name: (orders(1) if name == "orders" else []) for name in replay.CHANGE_TABLES}

    monkeypatch.setattr(replay, "Snapshot", Snapshot)
    monkeypatch.setattr(load_raw, "MIN_BATCH_SECONDS", 0)
    client = FakeBigQuery()
    plan, rows = load_raw.run_replay(client, "raw", Path("."), replay.Position(0, 1), SOURCES)
    assert plan.reset and plan.batches["orders"] == [0, 1]
    assert rows == {"orders": 2, "order_items": 0, "order_payments": 0, "order_reviews": 0}
    assert client.tables["raw.orders"].labels["replay_batch"] == "1"


def test_run_replay_does_nothing_when_the_tables_are_current():
    tables = {f"raw.{n}": change_table(0, 4, SOURCES[n]) for n in replay.CHANGE_TABLES}
    client = FakeBigQuery(tables)
    plan, rows = load_raw.run_replay(client, "raw", Path("."), replay.Position(0, 4), SOURCES)
    assert not plan.reset and not any(plan.batches.values())
    assert set(rows.values()) == {0} and client.loads == []


def test_ensure_datasets_creates_only_the_missing_ones():
    client = FakeBigQuery(datasets={"raw"})
    load_raw.ensure_datasets(client, "p", "southamerica-east1", ("raw", "ops"))
    assert client.datasets == {"raw", "ops"}


def test_write_audit_appends_one_json_line_per_row():
    client = FakeBigQuery()
    rows = [{"run_id": "r", "table_name": "orders", "rows": 2}, {"run_id": "r", "table_name": "x", "rows": 0}]
    load_raw.write_audit(client, "ops", rows)
    destination, data, _ = client.loads[0]
    assert destination == "p.ops.load_audit"
    assert [json.loads(line) for line in data.decode().splitlines()] == rows


def test_to_csv_adds_the_batch_date_and_load_time():
    text = load_raw.to_csv("orders", orders(1), 0, dt.datetime(2026, 1, 1, tzinfo=dt.UTC)).decode()
    assert text.splitlines()[1].endswith(f"0,{replay.as_of(0).isoformat()},2026-01-01T00:00:00+00:00")
