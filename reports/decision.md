# Decision: where should logistics money go?

Data as of 2018-01-15: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 41,574; late: 2,159 (4.9%).

Every day of delay costs rating until about 6 days late: from 3.85 on the promised day to 3.65 after one day and 1.89 after 6, while the 1-star share goes from 11.2% to 67.2%. After that the rating stays near 1.74. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 41,159 | 40,884 | 4.29 | 6.4% |
| on the promised day | 415 | 410 | 3.85 | 11.2% |
| 1 day late | 311 | 310 | 3.65 | 14.8% |
| 2 days late | 197 | 192 | 3.12 | 29.2% |
| 3 days late | 166 | 164 | 2.73 | 42.7% |
| 4 days late | 153 | 146 | 2.55 | 47.9% |
| 5 days late | 139 | 135 | 2.45 | 48.9% |
| 6 days late | 136 | 131 | 1.89 | 67.2% |
| 7 days late | 180 | 175 | 2.13 | 56.0% |
| 8 days late | 106 | 104 | 1.88 | 63.5% |
| 9 days late | 74 | 72 | 1.74 | 70.8% |
| 10 or more days late | 697 | 670 | 1.80 | 66.4% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
