# Decision: where should logistics money go?

Data as of 2018-01-11: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 41,071; late: 2,081 (4.8%).

Every day of delay costs rating until about 9 days late: from 3.84 on the promised day to 3.68 after one day and 1.71 after 9, while the 1-star share goes from 11.4% to 71.0%. After that the rating stays near 1.71. So money pays off inside the first 9 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 40,661 | 40,163 | 4.29 | 6.4% |
| on the promised day | 410 | 404 | 3.84 | 11.4% |
| 1 day late | 302 | 300 | 3.68 | 14.7% |
| 2 days late | 188 | 183 | 3.15 | 29.0% |
| 3 days late | 163 | 161 | 2.76 | 42.2% |
| 4 days late | 149 | 142 | 2.55 | 47.9% |
| 5 days late | 136 | 131 | 2.45 | 48.9% |
| 6 days late | 132 | 127 | 1.91 | 66.1% |
| 7 days late | 175 | 170 | 2.16 | 54.7% |
| 8 days late | 103 | 101 | 1.90 | 63.4% |
| 9 days late | 71 | 69 | 1.71 | 71.0% |
| 10 or more days late | 662 | 635 | 1.81 | 66.1% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
