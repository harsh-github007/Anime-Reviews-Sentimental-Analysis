# Results

178 reviews of 9 shows, each tagged by its author as Recommended (108), Mixed Feelings (29), Not Recommended (41).
Dropped before analysis: 0 with no verdict tag, 0 empty, 0 duplicates.

## The anime

The top 10 anime on MyAnimeList's top airing chart on 2026-12-02, and each one's newest 100 reviews.

| Chart rank | Anime | MAL score | Reviews |
| ---: | --- | ---: | ---: |
| 1 | Steel Ball Run: JoJo no Kimyou na Bouken | 9.02 | 21 |
| 2 | Black Clover 2nd Season | 8.89 | 14 |
| 3 | One Piece | 8.72 | 100 |
| 4 | Chiikawa | 8.64 | 7 |
| 5 | Kusuriya no Hitorigoto 3rd Season | 8.59 | 7 |
| 6 | Xian Ni | 8.47 | 14 |
| 7 | Tian Guan Cifu Short Films | 8.46 | 0 |
| 8 | Koori no Jouheki 2nd Season | 8.37 | 8 |
| 9 | Ao Ashi Season 2 | 8.32 | 3 |
| 10 | Tunshi Xingkong 4th Season | 8.32 | 4 |

## Latest reviews vs the MyAnimeList score

The score MyAnimeList shows is the average of every user's rating. Each review also carries its author's 1–10 rating, so the latest reviews can be checked against it.

Across the 9 shows with rated reviews, the latest reviews average **1.09 points below** the site score, and are **1.09 points away** on average. 4 of 9 land within half a point.

| Chart rank | Anime | MAL score | Latest reviews | Their average rating | Gap | Recommended | Reviews dated |
| ---: | --- | ---: | ---: | ---: | ---: | ---: | --- |
| 1 | Steel Ball Run: JoJo no Kimyou na Bouken | 9.02 | 21 | 6.05 | -2.97 | 38% | 2026-10-02 to 2026-11-28 |
| 2 | Black Clover 2nd Season | 8.89 | 14 | 7.93 | -0.96 | 71% | 2026-10-17 to 2026-11-28 |
| 3 | One Piece | 8.72 | 100 | 7.69 | -1.03 | 62% | 2025-06-02 to 2026-11-30 |
| 4 | Chiikawa | 8.64 | 7 | 8.29 | -0.35 | 100% | 2023-10-29 to 2026-05-19 |
| 5 | Kusuriya no Hitorigoto 3rd Season | 8.59 | 7 | 8.14 | -0.45 | 71% | 2026-10-16 to 2026-11-04 |
| 6 | Xian Ni | 8.47 | 14 | 7.14 | -1.33 | 64% | 2024-06-15 to 2026-11-27 |
| 7 | Tian Guan Cifu Short Films | 8.46 | 0 | – | – | – | no reviews |
| 8 | Koori no Jouheki 2nd Season | 8.37 | 8 | 6.25 | -2.12 | 38% | 2026-10-18 to 2026-11-24 |
| 9 | Ao Ashi Season 2 | 8.32 | 3 | 8.00 | -0.32 | 67% | 2026-10-20 to 2026-11-02 |
| 10 | Tunshi Xingkong 4th Season | 8.32 | 4 | 8.00 | -0.32 | 50% | 2024-04-06 to 2026-04-12 |

Reviews are a small, self-selected group: people who write a review often feel strongly, and a show's latest reviews reflect its latest episodes, while the site score covers everyone who rated it.

## What TextBlob says

TextBlob calls 90.4% of reviews positive. The reviewers themselves recommend 60.7% of the shows they review, and TextBlob scores 76% of **Not Recommended** reviews as positive.

![TextBlob polarity by verdict](figures/textblob_by_verdict.png)

## How well each method matches the verdict

Recommended vs Not Recommended: 149 reviews (108 vs 41). Five-fold cross-validation split by show, so every review is scored by a model that never saw that show. Balanced accuracy averages the hit rate on each verdict, so always answering "Recommended" scores 50%.

| Method | ROC AUC (95% CI) | Balanced accuracy, usual cut-off | Balanced accuracy, tuned cut-off | Not Recommended caught |
| --- | ---: | ---: | ---: | ---: |
| TextBlob | 0.85 (0.82–0.93) | 60% | 82% | 24% |
| VADER | 0.87 (0.84–0.95) | 73% | 75% | 49% |
| Trained on verdicts | 0.78 (0.70–0.83) | 61% | 71% | 29% |

Best at separating the verdicts: **VADER**.

![Methods](figures/methods.png)

## Three verdicts

Trained on all three tags, the model reaches a macro F1 of 0.40 and balanced accuracy of 42%. Rows are the reviewer's tag, columns the model's guess:

| | Recommended | Mixed Feelings | Not Recommended |
| --- | ---: | ---: | ---: |
| **Recommended** | 100 | 0 | 8 |
| **Mixed Feelings** | 22 | 1 | 6 |
| **Not Recommended** | 25 | 4 | 12 |

## What the trained model listens to

Words and phrases with the largest weights toward each verdict:

- **Recommended:** best, 10 10, the best, donghua, amazing, makes, greatest, chiikawa, journey, isn, the greatest, very, perfect, adventure, world
- **Not Recommended:** worst, bad, same, someone, boring, 20, then, the same, minutes, fight, the worst, tries, at all, your time, good

## Caveats

- Reviews of the top airing chart on MyAnimeList, downloaded 2026-12-02. Reviewers who write reviews are not all viewers, so these rates describe reviews, not audiences.
- A tag is a single summary of a long, often mixed review; some disagreement with any method is expected.
- Scores come from English text only; reviews in other languages were left as they are.
