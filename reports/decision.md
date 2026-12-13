# Decision: where should logistics money go?

Data as of 2018-01-18: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 42,261; late: 2,236 (5.0%).

Every day of delay costs rating until about 6 days late: from 3.86 on the promised day to 3.65 after one day and 1.85 after 6, while the 1-star share goes from 11.1% to 68.6%. After that the rating stays near 1.73. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 41,841 | 41,347 | 4.29 | 6.4% |
| on the promised day | 420 | 414 | 3.86 | 11.1% |
| 1 day late | 315 | 314 | 3.65 | 15.0% |
| 2 days late | 199 | 193 | 3.13 | 29.0% |
| 3 days late | 172 | 170 | 2.71 | 42.4% |
| 4 days late | 154 | 147 | 2.56 | 47.6% |
| 5 days late | 142 | 137 | 2.43 | 49.6% |
| 6 days late | 142 | 137 | 1.85 | 68.6% |
| 7 days late | 186 | 180 | 2.12 | 56.7% |
| 8 days late | 108 | 106 | 1.92 | 62.3% |
| 9 days late | 75 | 73 | 1.73 | 71.2% |
| 10 or more days late | 743 | 715 | 1.78 | 67.1% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
