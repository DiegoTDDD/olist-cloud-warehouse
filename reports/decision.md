# Decision: where should logistics money go?

Data as of 2018-01-09: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 40,554; late: 1,992 (4.7%).

Every day of delay costs rating until about 9 days late: from 3.85 on the promised day to 3.70 after one day and 1.71 after 9, while the 1-star share goes from 11.2% to 71.0%. After that the rating stays near 1.71. So money pays off inside the first 9 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 40,148 | 39,629 | 4.29 | 6.4% |
| on the promised day | 406 | 400 | 3.85 | 11.2% |
| 1 day late | 294 | 293 | 3.70 | 14.3% |
| 2 days late | 187 | 182 | 3.14 | 29.1% |
| 3 days late | 163 | 156 | 2.69 | 43.6% |
| 4 days late | 142 | 135 | 2.53 | 48.1% |
| 5 days late | 130 | 126 | 2.44 | 49.2% |
| 6 days late | 128 | 124 | 1.90 | 66.1% |
| 7 days late | 168 | 163 | 2.16 | 54.6% |
| 8 days late | 98 | 96 | 1.94 | 62.5% |
| 9 days late | 71 | 69 | 1.71 | 71.0% |
| 10 or more days late | 611 | 586 | 1.85 | 65.4% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
