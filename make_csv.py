import numpy as np
import pandas as pd
 
rng = np.random.default_rng(42)
n = 60
obs = pd.DataFrame({
    "id": range(1, n + 1),
    "espece": rng.choice(["Espece A", "Espece B"], n),
    "lon": rng.normal(5.73, 0.04, n),
    "lat": rng.normal(34.85, 0.03, n)})
obs.to_csv("observations.csv", index=False)
 
station = pd.DataFrame({"nom": ["Station"], "lon": [5.73], "lat": [34.85]})
station.to_csv("station.csv", index=False)
