On 24 December 2026 a dollar cost 1,705 pesos on the street in Argentina and 1,655 at the official rate, a gap of 3%. On 23 October 2023 the street price was three times the official one. This dataset has both rates, daily since 2011, collected by [Bluelytics](https://bluelytics.com.ar/).

The "blue" dollar is the price of dollars bought and sold informally, outside the banks. When the government limits how many dollars people can buy, the street price climbs above the official one, so the gap shows how scarce dollars are.

## What stands out

- **At its widest the gap was 199%.** On 23 October 2023, the day after the first round of the presidential election, the street price was 1,100 pesos and the official one 368.
- **The gap comes and goes with controls.** The [first controls](https://batimes.com.ar/news/opinion-and-analysis/argentinas-currency-and-capital-controls-cepo-in-review.phtml) of these years ended in December 2015, and the two prices then ran close together. Controls came back in September 2019, and the gap averaged 63% in 2020 and 101% in 2023.
- **A devaluation closed most of it.** In December 2023 the new government [moved the official rate](https://batimes.com.ar/news/economy/argentinas-milei-devalues-peso-by-54-in-first-batch-of-shock-measures.phtml) to 800 pesos, more than double. The gap fell from 153% on 7 December to 18% on the 14th.
- **Since controls were [eased in April 2025](https://www.thestar.com.my/news/world/2025/04/12/argentina-eases-fx-controls-in-major-policy-shift-ahead-of-imf-deal) it has stayed within 7%**, up to 25 December 2026. On some days the street was cheaper.
- **The peso has kept falling.** A dollar cost 4 pesos in January 2011.

## Data

- `data/daily.csv`: one row per day, with the buying and selling price in pesos on the street and at the official rate, and the gap between the two selling prices.

## Caveats

- **The street rate is an estimate.** No one records informal deals. Bluelytics takes the middle of the prices quoted by several Argentine news and price sites.
- **Prices are rounded to whole pesos**, which matters when a dollar cost 5 or 10. That is why we give the gap only from 2019. In 97 early cases the buying price is even above the selling price; we left them as published.
- **The official rate leaves out taxes.** For five years to December 2024 many buyers at the official rate also paid the [PAIS tax](https://taxnews.ey.com/news/2025-0160-argentina-eliminates-the-impuesto-pais) on top, so their real cost was higher.
- **Not adjusted for inflation**, which was very high in Argentina in these years.
- **Missing days:** weekends appear only from 2014 to May 2020. Nothing from 16 November to 7 December 2017, no official rate on 5 April 2013, and about 95 other weekdays missing, nearly all from 2011 to 2013.

## Source and licence

[Bluelytics](https://bluelytics.com.ar/api), retrieved 26 December 2026, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/): [credit Bluelytics](https://bluelytics.com.ar/acerca) when you use it. We put the two rates side by side and worked out the gap.

## Upkeep

Updated daily, Monday to Friday, by a job that fetches and checks the new prices. Figures quoted here and in the chart text are as of 24 December 2026 unless another date is given.
