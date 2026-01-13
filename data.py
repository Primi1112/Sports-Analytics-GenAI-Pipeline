import pandas as pd
import numpy as np

np.random.seed(42)
players = [f"Player_{i}" for i in range(1, 501)]
data = {
    "Player_Name": players,
    "Age": np.random.randint(18,36,500),
    "Matches_Played": np.random.randint(10,40,500),
    "Goals_Scored": np.random.randint(0,25,500),
    "Sprint_Speed_KMH": np.random.uniform(25,37,500),
    "Injury_History_Count": np.random.randint(0,5,500),
    "Market_Value_Euro": np.random.uniform(1,100,500),
}
df = pd.DataFrame(data)
df.loc[0 ,'Market_Value_Euro'] = -50  # Outlier Negative Value
df.loc[1,'Age'] = 150  # Outlier Age Impossible Value
df.to_csv("player_raw_data.csv", index=False)
print("dataset created and saved to player_raw_data..csv")