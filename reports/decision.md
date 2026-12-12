# Decision: where should logistics money go?

Data as of 2018-01-17: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 42,030; late: 2,211 (5.0%).

Every day of delay costs rating until about 6 days late: from 3.85 on the promised day to 3.65 after one day and 1.86 after 6, while the 1-star share goes from 11.2% to 68.2%. After that the rating stays near 1.74. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 41,611 | 41,108 | 4.29 | 6.4% |
| on the promised day | 419 | 411 | 3.85 | 11.2% |
| 1 day late | 313 | 310 | 3.65 | 14.8% |
| 2 days late | 197 | 192 | 3.12 | 29.2% |
| 3 days late | 172 | 170 | 2.71 | 42.4% |
| 4 days late | 154 | 146 | 2.55 | 47.9% |
| 5 days late | 140 | 136 | 2.44 | 49.3% |
| 6 days late | 140 | 135 | 1.86 | 68.2% |
| 7 days late | 184 | 178 | 2.13 | 56.2% |
| 8 days late | 107 | 105 | 1.91 | 62.9% |
| 9 days late | 74 | 72 | 1.74 | 70.8% |
| 10 or more days late | 730 | 703 | 1.79 | 67.0% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
