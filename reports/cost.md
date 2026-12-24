# Cost report (2026-12-24)

Prices: on-demand list price of $6.25/TiB. The project runs in the BigQuery sandbox,
so it is billed nothing; the dollars are what the same work would cost on demand.

## Build (latest prod dbt run)

80 queries processed 124.69 MB and would bill 680.00 MB ($0.0041 per build).

| dbt node | Queries | Processed | Billed |
|---|---|---|---|
| fct_orders | 5 | 28.10 MB | 70.00 MB |
| fct_order_items | 5 | 12.86 MB | 70.00 MB |
| assert_raw_one_version_per_batch | 1 | 11.80 MB | 40.00 MB |
| dim_customers | 3 | 8.66 MB | 10.00 MB |
| relationships_fct_orders_customer_id__customer_id__ref_dim_cust | 1 | 4.91 MB | 20.00 MB |
| source_relationships_raw_order_items_order_id__order_id__source | 1 | 4.00 MB | 20.00 MB |
| mart_monthly_kpis | 3 | 3.83 MB | 10.00 MB |
| assert_delivered_orders_have_a_delivery_date | 1 | 3.61 MB | 10.00 MB |
| accepted_values_stg_orders_status__delivered__shipped__canceled | 1 | 3.25 MB | 10.00 MB |
| source_not_null_raw_customers_customer_id | 1 | 3.22 MB | 10.00 MB |
| 50 other models and tests | 58 | 40.43 MB | 410.00 MB |

## Analyst queries: partitioned and clustered vs. unpartitioned

| Question | fct_orders (partitioned) | Unpartitioned copy | Bytes saved |
|---|---|---|---|
| GMV and orders in one month | 0.17 MB | 1.19 MB | 85% |
| Late rate in one state over a quarter | 0.14 MB | 1.18 MB | 88% |
| Orders by state for a year | 0.52 MB | 0.59 MB | 13% |
| Monthly late rate over the whole history (no filter: nothing to prune) | 0.45 MB | 0.45 MB | 0% |

Billing rounds every query up to at least 10 MB, so on a table this small the bill is the same either
way; the bytes read are what scale with data volume.

## Storage

| Dataset | Tables | Logical bytes |
|---|---|---|
| marts | 8 | 34.13 MB |
| ops | 2 | 0.07 MB |
| raw | 8 | 43.05 MB |
| staging | 7 | 0.00 MB |

Total 77.25 MB, 0.8% of the sandbox's 10 GiB lifetime allowance.
