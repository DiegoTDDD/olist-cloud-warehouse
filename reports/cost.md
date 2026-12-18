# Cost report (2026-12-18)

Prices: on-demand list price of $6.25/TiB. The project runs in the BigQuery sandbox,
so it is billed nothing; the dollars are what the same work would cost on demand.

## Build (latest prod dbt run)

80 queries processed 121.53 MB and would bill 680.00 MB ($0.0041 per build).

| dbt node | Queries | Processed | Billed |
|---|---|---|---|
| fct_orders | 5 | 27.22 MB | 70.00 MB |
| fct_order_items | 5 | 12.58 MB | 70.00 MB |
| assert_raw_one_version_per_batch | 1 | 11.31 MB | 40.00 MB |
| dim_customers | 3 | 8.66 MB | 10.00 MB |
| relationships_fct_orders_customer_id__customer_id__ref_dim_cust | 1 | 4.87 MB | 20.00 MB |
| source_relationships_raw_order_items_order_id__order_id__source | 1 | 3.82 MB | 20.00 MB |
| mart_monthly_kpis | 3 | 3.73 MB | 10.00 MB |
| assert_delivered_orders_have_a_delivery_date | 1 | 3.39 MB | 10.00 MB |
| source_not_null_raw_customers_customer_id | 1 | 3.22 MB | 10.00 MB |
| source_unique_raw_customers_customer_id | 1 | 3.22 MB | 10.00 MB |
| 50 other models and tests | 58 | 39.51 MB | 410.00 MB |

## Analyst queries: partitioned and clustered vs. unpartitioned

| Question | fct_orders (partitioned) | Unpartitioned copy | Bytes saved |
|---|---|---|---|
| GMV and orders in one month | 0.17 MB | 1.16 MB | 85% |
| Late rate in one state over a quarter | 0.11 MB | 1.15 MB | 90% |
| Orders by state for a year | 0.52 MB | 0.58 MB | 11% |
| Monthly late rate over the whole history (no filter: nothing to prune) | 0.43 MB | 0.43 MB | 0% |

Billing rounds every query up to at least 10 MB, so on a table this small the bill is the same either
way; the bytes read are what scale with data volume.

## Storage

| Dataset | Tables | Logical bytes |
|---|---|---|
| marts | 8 | 33.58 MB |
| ops | 2 | 0.06 MB |
| raw | 8 | 41.78 MB |
| staging | 7 | 0.00 MB |

Total 75.42 MB, 0.7% of the sandbox's 10 GiB lifetime allowance.
