# Cost report (2027-01-01)

Prices: on-demand list price of $6.25/TiB. The project runs in the BigQuery sandbox,
so it is billed nothing; the dollars are what the same work would cost on demand.

## Build (latest prod dbt run)

80 queries processed 129.02 MB and would bill 680.00 MB ($0.0041 per build).

| dbt node | Queries | Processed | Billed |
|---|---|---|---|
| fct_orders | 5 | 29.33 MB | 70.00 MB |
| fct_order_items | 5 | 13.22 MB | 70.00 MB |
| assert_raw_one_version_per_batch | 1 | 12.48 MB | 40.00 MB |
| dim_customers | 3 | 8.66 MB | 10.00 MB |
| relationships_fct_orders_customer_id__customer_id__ref_dim_cust | 1 | 4.97 MB | 20.00 MB |
| source_relationships_raw_order_items_order_id__order_id__source | 1 | 4.27 MB | 20.00 MB |
| mart_monthly_kpis | 3 | 3.97 MB | 10.00 MB |
| assert_delivered_orders_have_a_delivery_date | 1 | 3.92 MB | 10.00 MB |
| accepted_values_stg_orders_status__delivered__shipped__canceled | 1 | 3.55 MB | 10.00 MB |
| assert_watermark_covers_the_loaded_batches | 1 | 3.25 MB | 20.00 MB |
| 50 other models and tests | 58 | 41.40 MB | 400.00 MB |

## Analyst queries: partitioned and clustered vs. unpartitioned

| Question | fct_orders (partitioned) | Unpartitioned copy | Bytes saved |
|---|---|---|---|
| GMV and orders in one month | 0.17 MB | 1.23 MB | 86% |
| Late rate in one state over a quarter | 0.19 MB | 1.23 MB | 85% |
| Orders by state for a year | 0.52 MB | 0.62 MB | 16% |
| Monthly late rate over the whole history (no filter: nothing to prune) | 0.46 MB | 0.46 MB | 0% |

Billing rounds every query up to at least 10 MB, so on a table this small the bill is the same either
way; the bytes read are what scale with data volume.

## Storage

| Dataset | Tables | Logical bytes |
|---|---|---|
| marts | 8 | 34.94 MB |
| ops | 2 | 0.08 MB |
| raw | 8 | 44.80 MB |
| staging | 7 | 0.00 MB |

Total 79.82 MB, 0.8% of the sandbox's 10 GiB lifetime allowance.
