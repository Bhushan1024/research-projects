# Scalable Movie Recommendation with Apache Spark

**How well can a free cloud computer learn people's movie tastes from 10 million ratings?**

> Part of the **research-projects** collection. This branch, `spark-als-recommendation`, contains one research paper with its results.

This project builds a movie recommender (the same kind of system behind "Because you watched..." on Netflix) using **Apache Spark**, a tool made for processing very large datasets. It then measures how accurate the recommendations are and how the system copes as the data grows from 100 thousand to 10 million ratings.

The full write-up is a 5-page research paper in IEEE conference format:
**[Read the paper (PDF)](paper/Chavan_2026_Scalable_Movie_Recommendation_Spark_ALS.pdf)**

---

## In plain words: what is this about?

Streaming and shopping sites have millions of items, far too many for anyone to browse. So they predict what you will like, based on what you and people like you have rated before.

The difficulty is scale. A site with millions of users has billions of possible user–movie pairs, which is too much for one ordinary computer to handle comfortably. Tools like Apache Spark split this work into pieces and process them in parallel.

This project answers three questions:

1. **How detailed should the model be?** The model describes each user and movie with a handful of hidden "taste factors" (for example, how much a movie is action-heavy or romantic). How many factors give the best predictions?
2. **What happens as the data grows?** If we give the system 100 times more ratings, does it become 100 times slower?
3. **How much does "tuning" matter?** One setting, called regularization, stops the model from simply memorizing the data. How much difference does it make?

## Key findings

| Question | Answer |
|---|---|
| How accurate is it? | Predictions are off by **0.87 stars** on average (on a 5-star scale), **22.5% better** than just guessing the average rating. |
| How many taste factors? | **20 factors** was the sweet spot. Using 50 gave no improvement and took almost twice as long. |
| Does it scale? | **100× more data took only about 20× longer** to train (5 seconds → 106 seconds), and more data made predictions *more* accurate. |
| Does tuning matter? | **Yes, more than anything else.** A badly chosen regularization setting made the model worse than simple guessing. |

All of this ran on the **free tier of Google Colab** (2 CPU cores, 13.6 GB memory), showing that large-scale recommendation is practical even without expensive hardware.

### Results at a glance

| Accuracy vs. number of taste factors | Training time vs. data size | Accuracy vs. regularization |
|---|---|---|
| ![Accuracy vs rank](results/figures/fig1_rank_vs_rmse.png) | ![Training time vs data size](results/figures/fig2_time_vs_size.png) | ![Accuracy vs lambda](results/figures/fig3_lambda_vs_rmse.png) |

*Lower RMSE means more accurate predictions.*

---

## What's in this repository

| Path | What it is |
|---|---|
| `paper/Chavan_2026_Scalable_Movie_Recommendation_Spark_ALS.pdf` | The research paper (IEEE format) |
| `results/` | The three result tables as CSV files (open in Excel or Google Sheets) |
| `results/figures/` | The three charts used in the paper |
| `*.ipynb` | The Jupyter notebook that runs all experiments |

## Try it yourself

You don't need to install anything:

1. Go to [Google Colab](https://colab.research.google.com) and sign in with a Google account.
2. Choose **File → Upload notebook** and select the `.ipynb` file from this repository.
3. Click **Runtime → Run all**.

The notebook downloads the MovieLens data by itself, runs all three experiments (about 30–45 minutes on free Colab), and produces the same tables and charts. The last cell prints a summary of every key number.

## How it works (for the curious)

- **Data:** the [MovieLens](https://grouplens.org/datasets/movielens/) datasets from GroupLens: real movie ratings by real users, in three sizes (100K, 1M and 10M ratings).
- **Method:** Alternating Least Squares (ALS), a matrix factorization technique from Spark's MLlib library. It learns a short list of taste factors for every user and every movie, and predicts a rating by combining the two.
- **Measurement:** 80% of ratings are used for learning and 20% are hidden for testing. Accuracy is measured with RMSE (Root Mean Squared Error), roughly "how many stars off the predictions are." Training time is averaged over three runs.
- **Tools:** Python, PySpark (Apache Spark 4.0.5), pandas, matplotlib, Google Colab.

## Glossary

| Term | Meaning |
|---|---|
| **Recommender system** | Software that suggests items a user is likely to enjoy. |
| **Apache Spark** | A free tool for processing very large datasets by splitting work across many processors or computers. |
| **Collaborative filtering** | Recommending based on patterns in what similar people liked, rather than on item details. |
| **Taste factors (rank)** | Hidden qualities the model discovers by itself, such as how "action-heavy" a movie is. |
| **RMSE** | The average size of prediction errors, in stars. Lower is better. |
| **Regularization (λ)** | A setting that stops the model from memorizing its training data. |
| **Overfitting** | When a model memorizes training data and does worse on new data. |
| **Baseline** | The simplest possible method (here, always predicting the average rating), used for comparison. |

## Author

**Bhushan Vinayak Chavan**
Department of Computer Engineering (AIDS), AISSMS College of Engineering, Pune, India

Prepared for the course *Scalable Systems for Data Science*.

## Data credit

MovieLens data: F. M. Harper and J. A. Konstan, "The MovieLens Datasets: History and Context," *ACM Transactions on Interactive Intelligent Systems*, 2015. The datasets are downloaded from GroupLens when the notebook runs and are not stored in this repository.