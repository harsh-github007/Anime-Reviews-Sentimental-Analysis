# Sentiment in Anime Reviews: Checked Against the Reviewers' Own Verdicts

Can an automatic sentiment tool tell whether an anime review is positive? Every review on MyAnimeList carries the reviewer's own verdict: **Recommended**, **Mixed Feelings** or **Not Recommended**. This project downloads the reviews of the ten best-scored anime airing on MyAnimeList each month, uses those verdicts as ground truth, and measures how well common sentiment methods agree with them.

[![Analyse saved comments in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/harsh-github007/Anime-Reviews-Sentimental-Analysis/blob/main/notebooks/analyze_drive_comments.ipynb)

[Live website](https://harsh-github007.github.io/Anime-Reviews-Sentimental-Analysis/) · [Review-verdict analysis notebook](https://colab.research.google.com/github/harsh-github007/Anime-Reviews-Sentimental-Analysis/blob/main/notebooks/run_analysis.ipynb)

> **Results:** [`results/results.md`](results/results.md), refreshed on the 1st of every month.

## Interactive frontend

![Saved anime review coverage](assets/screenshot.jpg)

![Forum sentiment results across 12,337 comments](assets/discussions.jpg)

A research interface presents the saved Python analysis results, with:

- Reviewer verdict distributions and the gap between word polarity and recommendation.
- Searchable anime titles, a minimum-review filter, and accessible title detail dialogs.
- Model comparisons for balanced accuracy, negative-verdict recall, and ROC AUC, with default and training-fold-tuned thresholds.
- An explicit snapshot date, sample-size caveats, methodology, and links to the saved report and Colab notebook.
- Responsive layouts and reduced-motion support.

The frontend uses `results/metrics.json` and `results/anime.json` directly. It does not train models, run live inference, or collect review text. The existing Python pipeline and monthly workflow remain the source of the analysis. The audited snapshot has 178 reviews across 9 of the 10 selected titles. One Piece contributes 100 reviews (56.2%). Check the counts after each monthly refresh.

### Check threshold selection

Run `python -I tests/test_thresholds.py` from the repository root. The checks use only the standard library. They compare tied scores with an exhaustive search and check which titles enter each calibration.

For each held-out group of titles, the trained classifier now uses a second set of grouped folds inside its training data. These folds supply the scores for threshold selection. The search checks every distinct score and chooses the higher threshold on a tie. The report counts outer folds that use 0.5 because inner folds lack enough examples in both classes (`default_fallback_folds`). A missing class in a three-way training fold gets zero predicted probability.

The archived trained-model tuned score predates this separation. Treat it as exploratory until the next evaluation. Use the default-cutoff scores for historical comparisons. With only nine titles and one large cluster, the title bootstrap has limited resolution.

Run the website from the repository root:

```bash
python -m http.server 8000
# Open http://localhost:8000
```

No JavaScript dependencies or build step are required. The new Pages workflow publishes only the frontend assets and aggregate results on changes to main, and after successful monthly analysis. Set the repository’s GitHub Pages source to **GitHub Actions** to enable publishing.


## Why it's hard

Reviews are long, and they rarely stay on one side. A review that ends "not recommended" often praises the art, the soundtrack or the first few episodes before explaining what went wrong. Methods that count positive and negative words see all that praise and call the review positive. The reviewer's verdict shows what they actually concluded.

## Method

1. **Download** ([`scrape.py`](src/animesent/scrape.py)).
   - Takes the top 10 of MyAnimeList's "top airing" chart, the best-scored shows currently on air.
   - Keeps each one's newest 100 reviews (`--limit` changes this), including preliminary reviews written before the show finished.
   - Uses [Jikan](https://jikan.moe), a public read-only API over MyAnimeList data, and stays under its limits (fewer than one request a second). Jikan fetches from MyAnimeList live and often times out, so every request is retried with a growing wait.
   - When Jikan can't reach MyAnimeList, it reads MyAnimeList's own chart and review pages instead ([`mal_pages.py`](src/animesent/mal_pages.py)). These pages are open to general crawlers under MyAnimeList's robots.txt. Requests name the project in their user agent and are spaced 3 seconds apart, and the scraper stops if MyAnimeList refuses them.
2. **Load** ([`data.py`](src/animesent/data.py)).
   - Each review's tag is mapped to its verdict. Tags such as "Recommended Preliminary (3/12 eps)" are read by the phrase they contain.
   - Reviews with no verdict, empty text or duplicate text are dropped, and page furniture such as "Read more" is removed.
   - Usernames are replaced with a one-way hash.
3. **Score** every review with three off-the-shelf methods that need no training ([`methods.py`](src/animesent/methods.py)):
   - **TextBlob**, a widely used scorer that averages the polarity of English words.
   - **VADER**, a rule-based scorer built for short social media text.
   - **SiEBERT** (optional, needs a GPU), a RoBERTa-large model fine-tuned on reviews. Reviews longer than its 512-token window are judged on their opening and closing parts, where reviewers usually state their overall view.
4. **Train** a fourth method on the verdicts themselves: TF-IDF word and two-word features with logistic regression.
5. **Evaluate** ([`evaluate.py`](src/animesent/evaluate.py)):
   - **Main test:** Recommended vs Not Recommended. Mixed Feelings reviews are left out, since neither answer is right for them.
   - **Cross-validation is split by show.** Five folds, and each review is scored by a model that never saw any review of that show. Otherwise the trained model could learn show names instead of sentiment.
   - **Off-the-shelf methods are scored twice:** at the cut-off they are normally used with (TextBlob above 0, VADER at 0.05 or above, SiEBERT above 50%) and at a cut-off tuned on the training folds only.
   - **Metrics:** ROC AUC measures how well a score separates the two verdicts at any cut-off. Balanced accuracy averages the hit rate on each verdict, so a method that calls everything positive scores 50%.
   - **Confidence intervals** resample whole shows (a cluster bootstrap), because reviews of the same show are not independent.
   - **Three verdicts:** the trained model is also tested on all three tags.
6. **Latest reviews vs the site score:** for each show, the average 1–10 rating in its latest reviews next to the score MyAnimeList shows, and the gap between them.
7. **By show:** for shows with at least 20 reviews, the share of reviewers who recommend the show (with a Wilson interval), compared with what TextBlob and the trained model would report.

## Running it

**Automatically:** [`.github/workflows/monthly.yml`](.github/workflows/monthly.yml) downloads the reviews, runs the analysis and commits `results/` on the 1st of every month. It can also be started by hand from the *Actions* tab.

**Locally** (Python 3.10+):

```bash
pip install -e ".[test]"                              # add ,model for the transformer
python -m animesent scrape --top 10                   # writes data/reviews.csv (15–30 minutes)
python -m animesent --data data/reviews.csv --min-reviews 20
python -m pytest                                      # 28 tests on synthetic reviews, a fake API and sample pages
```

**In Colab:** the badge opens the Drive-only forum analysis. It reads raw JSON comments from `MyDrive/AnimeForum/checkpoints` and generates fresh VADER results without scraping; CPU is sufficient. For labelled review evaluation, use the [review-verdict notebook](https://colab.research.google.com/github/harsh-github007/Anime-Reviews-Sentimental-Analysis/blob/main/notebooks/run_analysis.ipynb). SiEBERT is optional in that separate notebook.

Outputs go to `results/`: `results.md`, `metrics.json`, `by_show.csv`, `anime.json` (the chosen anime) and three charts. They hold aggregate numbers only, no review text or usernames.

## Data

Reviews from [MyAnimeList](https://myanimelist.net), downloaded through the Jikan API. Each row has the anime, date, username, verdict tag, the reviewer's 1–10 score, whether it is preliminary or marked as a spoiler, and the review text. The analysis also accepts any `.xlsx` or `.csv` with `title`, `tag` and `text` columns.

**The raw reviews are not in this repository.** They were written by MyAnimeList users, whose terms don't allow them to be republished, and they include usernames. Only derived results are published here.

```
src/animesent/scrape.py     download the top anime and their reviews
src/animesent/mal_pages.py  read MyAnimeList's pages when the API is down
src/animesent/data.py       loading, verdict labels, anonymisation
src/animesent/methods.py    TextBlob, VADER, SiEBERT
src/animesent/evaluate.py   cross-validation, metrics, per-show results
src/animesent/report.py     charts and results.md
notebooks/run_analysis.ipynb
tests/                      pytest suite on synthetic reviews
```

## Saved forum analysis

The site also displays saved AniList/MyAnimeList discussion aggregates, separate from labelled review evaluation. VADER predictions describe the collected text; they are not verified recommendation labels. [Analyse existing Drive checkpoints](https://colab.research.google.com/github/harsh-github007/Anime-Reviews-Sentimental-Analysis/blob/main/notebooks/analyze_drive_comments.ipynb) without collecting new data.

New forum collection requires checking source permissions first. See [collection access and implementation notes](docs/forum-collection.md). The scraper is not presented as an approved data source.
