import numpy as np, pandas as pd

rng = np.random.default_rng(42)   # fixed seed -> same data every run
n = 300

# Categorical background variables
year = rng.choice(["1st","2nd","3rd","4th"], n, p=[.28,.27,.25,.20])
branch = rng.choice(["CSE","IT","ECE","Mechanical","Civil","Electrical"], n, p=[.3,.15,.2,.15,.1,.1])
gender = rng.choice(["Male","Female","Prefer not to say"], n, p=[.58,.39,.03])
residence = rng.choice(["Hostel","PG/Rented","With family"], n, p=[.45,.2,.35])
hostel = (residence == "Hostel")

# Core variables (the "true" model)
screen = np.clip(rng.gamma(4, 0.85, n) + hostel*0.6, 0.3, 11).round(1)
sleep = np.clip(7.6 - 0.28*screen - hostel*0.4 + rng.normal(0, 0.9, n), 3.5, 10).round(1)
sleep_weekend = np.clip(sleep + rng.normal(1.3, 0.7, n), 4, 12).round(1)
study = np.clip(rng.normal(2.3, 1.0, n), 0, 6).round(1)
cgpa = np.clip(5.2 + 0.22*sleep - 0.09*screen + 0.18*study + rng.normal(0, 0.65, n), 4.5, 9.9).round(2)

# Derived answers
bedtime = np.select([sleep>=8, sleep>=7, sleep>=6, sleep>=5],
                    ["Before 11 pm","11 pm–12 am","12–1 am","1–2 am"], "After 2 am")
phone_in_bed = np.select([screen<1.5, screen<3, screen<5], ["Never","Sometimes","Often"], "Always")
rested = np.clip(np.round(1 + (sleep-4)/1.3 + rng.normal(0, 0.6, n)), 1, 5).astype(int)

df = pd.DataFrame(dict(
    timestamp=pd.date_range("2026-11-10 09:00", periods=n, freq="38min").strftime("%d/%m/%Y %H:%M"),
    year=year, branch=branch, gender=gender, residence=residence, cgpa=cgpa, sleep=sleep,
    sleep_weekend=sleep_weekend, bedtime=bedtime, screen=screen, phone_in_bed=phone_in_bed,
    rested=rested, study_hours=study, consent="Yes"))

# Inject 9 realistic data-entry errors to test the cleaning step
df.loc[[17, 130], "cgpa"] = [78.5, 82.0]        # percentage typed instead of CGPA
df.loc[[171], "cgpa"] = np.nan                  # skipped question
df.loc[[44, 238], "sleep"] = np.nan
df.loc[[90, 271], "sleep"] = [20, 1]            # impossible values
df.loc[[63], "screen"] = np.nan
df.loc[[205], "screen"] = 25

df.to_csv("data/survey.csv", index=False)   # run from the repository root
print(df.shape)
