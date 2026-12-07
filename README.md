# Sleep Duration, Screen Time and Academic Performance: A Simulation-Based Statistical Study of Engineering Students

**Author:** Bhushan Vinayak Chavan
Department of Computer Engineering (AIDS), AISSMS College of Engineering, Pune, India

**Course:** Mathematical Foundations for Data Science (CC Activity)
**Year:** 2026

📄 **Paper:** [paper/Chavan_2026_Sleep_ScreenTime_Academic_Performance.pdf](paper/Chavan_2026_Sleep_ScreenTime_Academic_Performance.pdf) (IEEE format, 6 pages)

---

## Overview

This study tests whether a standard statistical workflow can correctly detect how sleep and recreational screen time relate to CGPA. Instead of real survey responses, it uses a **simulated dataset of 300 engineering students** generated from a known model, so every result can be checked against the true effects built into the data.

> **Note:** All data in this repository is simulated. The results describe the model, not real students.

## Methods

- Data simulation in Python (NumPy, random seed 42), with 9 deliberately injected data-entry errors
- Data cleaning and descriptive statistics
- Welch's t-test with a bootstrap confidence interval
- One-way ANOVA with Tukey's HSD post-hoc test
- Chi-square test of independence
- Multiple linear regression (least squares)

## Key Results

| Hypothesis | Test | Result |
|---|---|---|
| H1: CGPA differs by sleep group (≥ 7 h vs < 7 h) | Welch's t-test | t = 4.18, p < 0.001 (6.99 vs 6.58) |
| H2: CGPA differs by screen-time group | One-way ANOVA | F(2, 288) = 21.87, p < 0.001 |
| H3: Sleep group is linked to screen-time group | Chi-square | χ²(2) = 25.00, p < 0.001 |
| H4: Sleep and screen time predict CGPA | Multiple regression | R² = 0.212, p < 0.001 |

The regression estimated +0.193 CGPA per hour of sleep (true value 0.22) and −0.125 per hour of screen time (true value −0.09). Both true values fall inside the 95% confidence intervals.

**Main takeaway:** sleep and screen time are linked, so they must be analysed together. Testing either one alone overstates its effect.

## Repository Structure

```
sleep-screentime-study/
├── README.md
├── requirements.txt
├── Sleep_ScreenTime_Simulation_Study.ipynb   # analysis notebook (all tests, tables and figures)
├── simulate_data.py                          # generates data/survey.csv
├── paper/
│   └── Chavan_2026_Sleep_ScreenTime_Academic_Performance.pdf   # final paper (IEEE)
├── data/
│   └── survey.csv                            # simulated dataset (300 rows, 14 columns)
└── figures/                                  # Fig. 1–3 used in the paper
```

## How to Reproduce

1. **Create the data (optional):** `survey.csv` is already in `data/`. To regenerate it, run from the repository root:

   ```bash
   pip install -r requirements.txt
   python simulate_data.py
   ```

   The fixed random seed (42) gives exactly the same file every time.

2. **Run the analysis:** open `Sleep_ScreenTime_Simulation_Study.ipynb` in Google Colab, upload `data/survey.csv`, and run all cells.

The bootstrap interval uses random resampling, so its last decimal can vary slightly between runs. All other results are exact.

## Citation

B. V. Chavan, "Sleep duration, screen time and academic performance: A simulation-based statistical study of engineering students," Dept. of Computer Engineering (AIDS), AISSMS College of Engineering, Pune, India, 2026.
