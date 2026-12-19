# Decision: where should logistics money go?

Data as of 2018-01-24: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 43,453; late: 2,322 (5.1%).

Every day of delay costs rating until about 6 days late: from 3.86 on the promised day to 3.64 after one day and 1.86 after 6, while the 1-star share goes from 11.2% to 68.1%. After that the rating stays near 1.73. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 43,028 | 42,468 | 4.29 | 6.4% |
| on the promised day | 425 | 419 | 3.86 | 11.2% |
| 1 day late | 319 | 317 | 3.64 | 15.1% |
| 2 days late | 204 | 199 | 3.14 | 29.1% |
| 3 days late | 174 | 172 | 2.69 | 42.4% |
| 4 days late | 158 | 150 | 2.55 | 47.3% |
| 5 days late | 148 | 144 | 2.40 | 50.7% |
| 6 days late | 143 | 138 | 1.86 | 68.1% |
| 7 days late | 190 | 184 | 2.13 | 56.5% |
| 8 days late | 109 | 106 | 1.92 | 62.3% |
| 9 days late | 75 | 73 | 1.73 | 71.2% |
| 10 or more days late | 802 | 773 | 1.76 | 67.8% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
