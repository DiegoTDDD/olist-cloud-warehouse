# Decision: where should logistics money go?

Data as of 2018-01-25: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 43,745; late: 2,335 (5.1%).

Every day of delay costs rating until about 6 days late: from 3.86 on the promised day to 3.65 after one day and 1.86 after 6, while the 1-star share goes from 11.2% to 68.3%. After that the rating stays near 1.72. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 43,318 | 42,773 | 4.29 | 6.4% |
| on the promised day | 427 | 420 | 3.86 | 11.2% |
| 1 day late | 320 | 319 | 3.65 | 15.0% |
| 2 days late | 204 | 199 | 3.14 | 29.1% |
| 3 days late | 174 | 172 | 2.69 | 42.4% |
| 4 days late | 158 | 151 | 2.55 | 47.0% |
| 5 days late | 149 | 144 | 2.40 | 50.7% |
| 6 days late | 144 | 139 | 1.86 | 68.3% |
| 7 days late | 191 | 185 | 2.12 | 56.8% |
| 8 days late | 110 | 107 | 1.91 | 62.6% |
| 9 days late | 76 | 74 | 1.72 | 71.6% |
| 10 or more days late | 809 | 780 | 1.76 | 67.8% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
