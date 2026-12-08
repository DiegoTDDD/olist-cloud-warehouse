# Decision: where should logistics money go?

Data as of 2018-01-13: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 41,448; late: 2,132 (4.9%).

Every day of delay costs rating until about 9 days late: from 3.85 on the promised day to 3.67 after one day and 1.70 after 9, while the 1-star share goes from 11.3% to 71.4%. After that the rating stays near 1.70. So money pays off inside the first 9 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 41,033 | 40,629 | 4.29 | 6.4% |
| on the promised day | 415 | 408 | 3.85 | 11.3% |
| 1 day late | 311 | 304 | 3.67 | 14.8% |
| 2 days late | 194 | 189 | 3.11 | 29.6% |
| 3 days late | 165 | 163 | 2.74 | 42.3% |
| 4 days late | 151 | 144 | 2.54 | 47.9% |
| 5 days late | 136 | 132 | 2.47 | 48.5% |
| 6 days late | 135 | 130 | 1.89 | 66.9% |
| 7 days late | 180 | 175 | 2.13 | 56.0% |
| 8 days late | 105 | 103 | 1.88 | 64.1% |
| 9 days late | 72 | 70 | 1.70 | 71.4% |
| 10 or more days late | 683 | 656 | 1.81 | 66.2% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
