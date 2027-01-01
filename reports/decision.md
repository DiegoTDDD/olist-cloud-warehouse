# Decision: where should logistics money go?

Data as of 2018-02-06: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 46,348; late: 2,420 (5.0%).

Every day of delay costs rating until about 9 days late: from 3.86 on the promised day to 3.63 after one day and 1.69 after 9, while the 1-star share goes from 11.0% to 72.7%. After that the rating stays near 1.69. So money pays off inside the first 9 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 45,913 | 45,332 | 4.28 | 6.5% |
| on the promised day | 435 | 428 | 3.86 | 11.0% |
| 1 day late | 329 | 328 | 3.63 | 15.6% |
| 2 days late | 207 | 202 | 3.14 | 28.7% |
| 3 days late | 182 | 179 | 2.64 | 43.6% |
| 4 days late | 163 | 156 | 2.53 | 48.1% |
| 5 days late | 154 | 150 | 2.39 | 51.3% |
| 6 days late | 147 | 142 | 1.84 | 69.0% |
| 7 days late | 195 | 189 | 2.13 | 56.1% |
| 8 days late | 112 | 109 | 1.90 | 62.4% |
| 9 days late | 79 | 77 | 1.69 | 72.7% |
| 10 or more days late | 852 | 822 | 1.73 | 69.2% |

Late rate by purchase month peaked at 12.2% in 201711 (months 2017-01 to 2017-11, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
