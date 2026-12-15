# Results

183 reviews of 9 shows, each tagged by its author as Recommended (110), Mixed Feelings (34), Not Recommended (39).
Dropped before analysis: 0 with no verdict tag, 0 empty, 0 duplicates.

## The anime

The top 10 anime on MyAnimeList's top airing chart on 2026-12-15, and each one's newest 100 reviews.

| Chart rank | Anime | MAL score | Reviews |
| ---: | --- | ---: | ---: |
| 1 | Steel Ball Run: JoJo no Kimyou na Bouken | 9.0 | 18 |
| 2 | Black Clover 2nd Season | 8.89 | 19 |
| 3 | One Piece | 8.72 | 100 |
| 4 | Chiikawa | 8.64 | 7 |
| 5 | Kusuriya no Hitorigoto 3rd Season | 8.58 | 6 |
| 6 | Xian Ni | 8.47 | 14 |
| 7 | Koori no Jouheki 2nd Season | 8.46 | 11 |
| 8 | Tian Guan Cifu Short Films | 8.46 | 0 |
| 9 | Ao Ashi Season 2 | 8.34 | 4 |
| 10 | Tunshi Xingkong 4th Season | 8.32 | 4 |

## Latest reviews vs the MyAnimeList score

The score MyAnimeList shows is the average of every user's rating. Each review also carries its author's 1–10 rating, so the latest reviews can be checked against it.

Across the 9 shows with rated reviews, the latest reviews average **1.15 points below** the site score, and are **1.15 points away** on average. 3 of 9 land within half a point.

| Chart rank | Anime | MAL score | Latest reviews | Their average rating | Gap | Recommended | Reviews dated |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | Steel Ball Run: JoJo no Kimyou na Bouken | 9.0 | 18 | 6.61 | -2.39 | 50% | 2026-10-02 to 2026-12-11 |
| 2 | Black Clover 2nd Season | 8.89 | 19 | 7.47 | -1.42 | 68% | 2026-10-17 to 2026-12-13 |
| 3 | One Piece | 8.72 | 100 | 7.63 | -1.09 | 61% | 2025-06-09 to 2026-12-13 |
| 4 | Chiikawa | 8.64 | 7 | 8.29 | -0.35 | 100% | 2023-10-29 to 2026-05-19 |
| 5 | Kusuriya no Hitorigoto 3rd Season | 8.58 | 6 | 8.17 | -0.41 | 67% | 2026-10-16 to 2026-10-31 |
| 6 | Xian Ni | 8.47 | 14 | 6.79 | -1.68 | 57% | 2024-06-15 to 2026-12-07 |
| 7 | Koori no Jouheki 2nd Season | 8.46 | 11 | 7.09 | -1.37 | 45% | 2026-10-18 to 2026-12-11 |
| 8 | Tian Guan Cifu Short Films | 8.46 | 0 | – | – | – | no reviews |
| 9 | Ao Ashi Season 2 | 8.34 | 4 | 7.00 | -1.34 | 25% | 2026-10-27 to 2026-12-13 |
| 10 | Tunshi Xingkong 4th Season | 8.32 | 4 | 8.00 | -0.32 | 50% | 2024-04-06 to 2026-04-12 |

Reviews are a small, self-selected group: people who write a review often feel strongly, and a show's latest reviews reflect its latest episodes, while the site score covers everyone who rated it.

## What TextBlob says

TextBlob calls 90.7% of reviews positive. The reviewers themselves recommend 60.1% of the shows they review, and TextBlob scores 74% of **Not Recommended** reviews as positive.

![TextBlob polarity by verdict](figures/textblob_by_verdict.png)

## How well each method matches the verdict

Recommended vs Not Recommended: 149 reviews (110 vs 39). Five-fold cross-validation split by show, so every review is scored by a model that never saw that show. Balanced accuracy averages the hit rate on each verdict, so always answering "Recommended" scores 50%.

| Method | ROC AUC (95% CI) | Balanced accuracy, usual cut-off | Balanced accuracy, tuned cut-off | Not Recommended caught |
| --- | ---: | ---: | ---: | ---: |
| TextBlob | 0.84 (0.81–0.95) | 61% | 79% | 26% |
| VADER | 0.86 (0.83–0.90) | 73% | 77% | 49% |
| Trained on verdicts | 0.73 (0.63–0.86) | 57% | 66% | 18% |

Best at separating the verdicts: **VADER**.

![Methods](figures/methods.png)

## Three verdicts

Trained on all three tags, the model reaches a macro F1 of 0.37 and balanced accuracy of 38%. Rows are the reviewer's tag, columns the model's guess:

| | Recommended | Mixed Feelings | Not Recommended |
| --- | ---: | ---: | ---: |
| **Recommended** | 100 | 5 | 5 |
| **Mixed Feelings** | 26 | 4 | 4 |
| **Not Recommended** | 29 | 5 | 5 |

## What the trained model listens to

Words and phrases with the largest weights toward each verdict:

- **Recommended:** 10 10, best, amazing, isn, donghua, the best, greatest, chiikawa, makes, feel, jojo, really, the greatest, journey, adventure
- **Not Recommended:** boring, worst, your time, good, same, at all, bad, out of, fight, plot, the worst, tries, 20, to make, the same

## Caveats

- Reviews of the top airing chart on MyAnimeList, downloaded 2026-12-15. Reviewers who write reviews are not all viewers, so these rates describe reviews, not audiences.
- A tag is a single summary of a long, often mixed review; some disagreement with any method is expected.
- Scores come from English text only; reviews in other languages were left as they are.
