# Decision: where should logistics money go?

Data as of 2018-01-08: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 40,296; late: 1,944 (4.6%).

Every day of delay costs rating until about 9 days late: from 3.85 on the promised day to 3.70 after one day and 1.71 after 9, while the 1-star share goes from 11.2% to 71.0%. After that the rating stays near 1.71. So money pays off inside the first 9 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 39,892 | 39,613 | 4.29 | 6.4% |
| on the promised day | 404 | 400 | 3.85 | 11.2% |
| 1 day late | 294 | 293 | 3.70 | 14.3% |
| 2 days late | 187 | 182 | 3.14 | 29.1% |
| 3 days late | 157 | 155 | 2.68 | 43.9% |
| 4 days late | 137 | 130 | 2.52 | 47.7% |
| 5 days late | 130 | 126 | 2.44 | 49.2% |
| 6 days late | 124 | 120 | 1.89 | 66.7% |
| 7 days late | 168 | 163 | 2.16 | 54.6% |
| 8 days late | 98 | 96 | 1.94 | 62.5% |
| 9 days late | 71 | 69 | 1.71 | 71.0% |
| 10 or more days late | 578 | 553 | 1.86 | 65.1% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
