# Decision: where should logistics money go?

Data as of 2018-01-29: the warehouse replays the Olist history one day per real day (docs/adr/0006), so these numbers move as deliveries and reviews arrive.

Delivered orders that arrived on time or early: 44,452; late: 2,363 (5.0%).

Every day of delay costs rating until about 6 days late: from 3.86 on the promised day to 3.65 after one day and 1.85 after 6, while the 1-star share goes from 11.1% to 68.6%. After that the rating stays near 1.71. So money pays off inside the first 6 days of a delay: turning a 3-day delay into a 1-day one recovers rating; turning a 20-day delay into a 12-day one recovers almost none.

| Delivery | Orders | Reviewed | Average rating | 1-star share |
|---|---|---|---|---|
| early | 44,024 | 43,719 | 4.29 | 6.5% |
| on the promised day | 428 | 423 | 3.86 | 11.1% |
| 1 day late | 321 | 320 | 3.65 | 15.0% |
| 2 days late | 206 | 201 | 3.14 | 28.9% |
| 3 days late | 176 | 174 | 2.69 | 41.9% |
| 4 days late | 161 | 154 | 2.52 | 48.0% |
| 5 days late | 149 | 145 | 2.41 | 50.3% |
| 6 days late | 145 | 140 | 1.85 | 68.6% |
| 7 days late | 191 | 185 | 2.12 | 56.8% |
| 8 days late | 112 | 109 | 1.90 | 62.4% |
| 9 days late | 77 | 75 | 1.71 | 72.0% |
| 10 or more days late | 825 | 795 | 1.75 | 68.3% |

Late rate by purchase month peaked at 6.6% in 201704 (months 2017-01 to 2017-10, whose deliveries have had time to arrive). Correlation in observational data: late orders may differ in other ways.
