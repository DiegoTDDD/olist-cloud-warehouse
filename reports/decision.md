# Decision: where should logistics money go?

Data as of 2018-02-01: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 45,407; late: 2,387 (5.0%).

Every day of delay costs rating until about 6 days late: from 3.86 on the promised day to 3.65 after one day and 1.84 after 6, while the 1-star share goes from 11.1% to 69.0%. After that the rating stays near 1.71. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 44,976 | 44,401 | 4.29 | 6.5% |
| on the promised day | 431 | 423 | 3.86 | 11.1% |
| 1 day late | 324 | 322 | 3.65 | 14.9% |
| 2 days late | 206 | 201 | 3.14 | 28.9% |
| 3 days late | 177 | 175 | 2.68 | 42.3% |
| 4 days late | 162 | 155 | 2.51 | 48.4% |
| 5 days late | 153 | 149 | 2.40 | 51.0% |
| 6 days late | 147 | 142 | 1.84 | 69.0% |
| 7 days late | 195 | 189 | 2.13 | 56.1% |
| 8 days late | 112 | 109 | 1.90 | 62.4% |
| 9 days late | 77 | 75 | 1.71 | 72.0% |
| 10 or more days late | 834 | 804 | 1.74 | 68.7% |

Late rate by purchase month peaked at 12.2% in 201711 (months 2017-01 to 2017-11, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
