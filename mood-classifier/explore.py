import pandas as pd
df = pd.read_csv("data/spotify_Tracks.csv")
print(df.shape)
print(df["track_genre"].nunique())


