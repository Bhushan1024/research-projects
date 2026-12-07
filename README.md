# Sleep, Screen Time and Grades in Engineering Students

**Do students who sleep more and spend less time on their phones get better grades?**

Part of the **research-projects** collection. This branch, `sleep-screentime-study`, contains one research paper with its results.

I built a computer simulation of 300 engineering students, each with a nightly sleep time, a daily phone screen time and a CGPA (grade score from 0 to 10), using Python in Google Colab. I then measured how much sleep and screen time affect CGPA, and checked whether standard statistical tests could find the effects I had hidden in the data. It is the same idea as a fire drill before a real emergency: you rehearse with a situation you fully control, so you can trust your process when the real thing happens.

The full write-up is a **6-page research paper in IEEE conference format**: [Read the paper (PDF)](paper/Chavan_2026_Sleep_ScreenTime_Academic_Performance.pdf)

---

## In plain words: what is this about?

Most college students know the late-night trade-off. An assignment is due, reels keep playing, and sleep is the first thing to go. Doctors recommend 7 to 9 hours of sleep for young adults, yet many students get far less, and a lot of that lost time goes to the phone. The worry is that this shows up in grades.

The tricky part is that these habits are tangled together: students who use their phones late usually also sleep less, so it is hard to tell which habit is really affecting grades. Real survey data is also messy, with typos and skipped answers. To check that my analysis could handle both problems, I first tested it on simulated data where I already knew the right answers, using Python's data and statistics libraries.

This project answers **three** questions:

1. **Do students who sleep at least 7 hours get higher grades?** I compared the average CGPA of students sleeping 7 hours or more with those sleeping less.
2. **Does more screen time go with lower grades?** I split students into light, moderate and heavy phone users and compared their average CGPA.
3. **Can standard statistical tests find the true effects hidden in the data?** Because I set the rules of the simulation myself, I could check whether the methods recovered them correctly.

## Key findings

| Question | Answer |
|---|---|
| Do 7+ hours of sleep go with higher CGPA? | **Yes: average CGPA 6.99 vs 6.58** for those sleeping less |
| Does more screen time go with lower CGPA? | **Yes: CGPA fell from 7.09 (under 2 h/day) to 6.79 (2 to 4 h) to 6.32 (over 4 h)** |
| Are sleep and phone use connected? | **Yes: only 9% of heavy phone users slept 7+ hours, vs 44% of light users** |
| Did the methods find the hidden effects? | **Yes: estimated +0.19 CGPA per hour of sleep (true value 0.22) and −0.12 per hour of screen time (true value −0.09)**, both inside the 95% confidence ranges |

Everything runs on a free Google Colab notebook in under a minute, which shows that this kind of study needs no special hardware, and the fixed random seed means anyone gets exactly the same results.

> ⚠️ **Note:** The students in this study are simulated, not real people. The results show how the methods behave, not facts about real students.

## Results at a glance

| Fig. 1: How long students sleep | Fig. 2: Sleep vs CGPA | Fig. 3: CGPA by screen-time group |
|---|---|---|
| ![Distribution of sleep hours](results/figures/fig1_sleep_distribution.png) | ![Sleep vs CGPA](results/figures/fig2_sleep_vs_cgpa.png) | ![CGPA by screen-time group](results/figures/fig3_cgpa_by_screen_time.png) |
| Most students sleep less than the recommended 7 hours (dashed line). | Each dot is a student. The rising line shows that more sleep goes with a higher CGPA. | The boxes move down as screen time goes up: heavy phone users have the lowest CGPA. |

In Fig. 2 and Fig. 3, **higher means better grades**.

## What's in this repository

| Path | What it is |
|---|---|
| `paper/Chavan_2026_Sleep_ScreenTime_Academic_Performance.pdf` | The research paper (IEEE format) |
| `data/survey.csv` | The simulated dataset, one row per student (open in Excel or Google Sheets) |
| `results/figures/` | The charts used in the paper |
| `Sleep_ScreenTime_Simulation_Study.ipynb` | The Jupyter notebook that runs all the tests |
| `simulate_data.py` | The code that created the simulated dataset |
| `requirements.txt` | The Python libraries needed to run the code locally |

## Try it yourself

You don't need to install anything:

1. Go to [Google Colab](https://colab.research.google.com/) and sign in with a Google account.
2. Choose **File → Upload notebook** and select `Sleep_ScreenTime_Simulation_Study.ipynb` from this repository.
3. Click the **folder icon** on the left and upload `data/survey.csv` from this repository.
4. Click **Runtime → Run all**.

The notebook cleans the data, runs every statistical test and draws the charts by itself. It takes under a minute, and the results appear directly below each code cell, ending with the full regression summary and the three charts.

*Optional:* to recreate `survey.csv` from scratch, run `python simulate_data.py` from this folder (after `pip install -r requirements.txt`). It produces the identical file every time.

## How it works (for the curious)

- **Data:** a simulated survey of 300 engineering students (`data/survey.csv`), generated by `simulate_data.py` with random seed 42. It mirrors a 13-question Google Form (included in the paper's appendix) and contains 9 deliberate typing mistakes to test the cleaning step, which leaves 291 valid records.
- **Method:** students were compared in groups (by sleep and by screen time) using standard significance tests, and a regression model estimated how much each extra hour of sleep or screen time changes CGPA while holding the other steady.
- **Measurement:** each result was checked for statistical significance (all had p < 0.001), and the regression estimates were compared with the true values built into the simulation. A bootstrap with 5,000 resamples gave a second confidence range for the sleep-group difference.
- **Tools:** Python, with pandas and NumPy (data handling), SciPy and statsmodels (statistical tests), and Matplotlib and Seaborn (charts), all run in Google Colab.

## Glossary

| Term | Meaning |
|---|---|
| CGPA | A student's overall grade score on a 0 to 10 scale. |
| Simulation | Creating realistic pretend data on a computer, following rules you choose. |
| Statistically significant | The difference is very unlikely to be due to chance alone. |
| p-value | How likely a result this strong would be if there were really no effect. Smaller means stronger evidence. |
| Regression | A method that estimates how much one thing changes when another changes, keeping other factors steady. |
| Confidence interval | A range of values that very likely contains the true answer. |
| Random seed | A starting number that makes "random" data come out the same every time, so others can repeat the work. |

## Author

**Bhushan Vinayak Chavan**
Department of Computer Engineering (AIDS), AISSMS College of Engineering, Pune, India
bhushanchavan2710@gmail.com

Prepared for the course **Mathematical Foundations for Data Science**.

## Data credit

No external dataset was used. The data was simulated by the author (B. V. Chavan, 2026) using `simulate_data.py`, and it is stored in this repository as `data/survey.csv`. The notebook reads this file; it does not download anything.