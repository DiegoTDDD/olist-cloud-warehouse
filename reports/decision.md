# Decision: where should logistics money go?

Data as of 2018-01-05: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 39,978; late: 1,877 (4.5%).

Every day of delay costs rating until about 6 days late: from 3.85 on the promised day to 3.73 after one day and 1.89 after 6, while the 1-star share goes from 11.3% to 66.7%. After that the rating stays near 1.74. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 39,581 | 39,097 | 4.29 | 6.4% |
| on the promised day | 397 | 388 | 3.85 | 11.3% |
| 1 day late | 286 | 282 | 3.73 | 13.8% |
| 2 days late | 177 | 169 | 3.08 | 30.8% |
| 3 days late | 151 | 150 | 2.69 | 44.0% |
| 4 days late | 134 | 127 | 2.55 | 47.2% |
| 5 days late | 130 | 126 | 2.44 | 49.2% |
| 6 days late | 124 | 120 | 1.89 | 66.7% |
| 7 days late | 166 | 161 | 2.16 | 54.7% |
| 8 days late | 95 | 93 | 1.91 | 63.4% |
| 9 days late | 68 | 66 | 1.74 | 69.7% |
| 10 or more days late | 546 | 521 | 1.90 | 63.9% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
