# Decision: where should logistics money go?

Data as of 2018-01-12: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 41,304; late: 2,107 (4.9%).

Every day of delay costs rating until about 9 days late: from 3.85 on the promised day to 3.67 after one day and 1.71 after 9, while the 1-star share goes from 11.4% to 71.0%. After that the rating stays near 1.71. So money pays off inside the first 9 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 40,891 | 40,407 | 4.29 | 6.4% |
| on the promised day | 413 | 405 | 3.85 | 11.4% |
| 1 day late | 304 | 301 | 3.67 | 14.6% |
| 2 days late | 192 | 187 | 3.12 | 29.9% |
| 3 days late | 164 | 162 | 2.75 | 42.6% |
| 4 days late | 149 | 142 | 2.55 | 47.9% |
| 5 days late | 136 | 132 | 2.47 | 48.5% |
| 6 days late | 135 | 130 | 1.89 | 66.9% |
| 7 days late | 177 | 172 | 2.15 | 55.2% |
| 8 days late | 103 | 101 | 1.90 | 63.4% |
| 9 days late | 71 | 69 | 1.71 | 71.0% |
| 10 or more days late | 676 | 649 | 1.81 | 66.1% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
