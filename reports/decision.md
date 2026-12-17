# Decision: where should logistics money go?

Data as of 2018-01-22: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 42,824; late: 2,282 (5.1%).

Every day of delay costs rating until about 6 days late: from 3.86 on the promised day to 3.64 after one day and 1.85 after 6, while the 1-star share goes from 11.2% to 68.6%. After that the rating stays near 1.73. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 42,401 | 42,107 | 4.29 | 6.4% |
| on the promised day | 423 | 418 | 3.86 | 11.2% |
| 1 day late | 317 | 316 | 3.64 | 15.2% |
| 2 days late | 204 | 199 | 3.14 | 29.1% |
| 3 days late | 174 | 172 | 2.69 | 42.4% |
| 4 days late | 154 | 147 | 2.56 | 47.6% |
| 5 days late | 145 | 141 | 2.43 | 49.6% |
| 6 days late | 142 | 137 | 1.85 | 68.6% |
| 7 days late | 189 | 183 | 2.11 | 56.8% |
| 8 days late | 108 | 106 | 1.92 | 62.3% |
| 9 days late | 75 | 73 | 1.73 | 71.2% |
| 10 or more days late | 774 | 745 | 1.78 | 67.1% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
