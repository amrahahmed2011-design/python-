import pandas as pd

print("PANDAS SERIES")
scores = [56700,98500,87900,34500,12300]
players = pd.Series(scores, index=["nightwolf","starblaze","pixelking","cyberfox","ironstorm"])
print(players)

print()
print("PANDAS DATAFRAME")
data = {
    "Player": ["nightwolf","starblaze","pixelking","cyberfox","ironstorm"],
    "Score": [56700,98500,87900,34500,12300],
    "Levels": [10,15,12,8,5],
    "Wins": [501,101,834,312,189]
}
df = pd.DataFrame(data)
print(df)

#access rows using .loc
print()
print("ACCESSING ROWS USING .LOC")
print("ROW 0(TOP PLAYER):")
print(df.loc[0])
print()
print("ROW 2 AND ROW 3:")
print(df.loc[2:3])

print()
print("READING A CVS FILE")
full_df = pd.read_csv("leaderboard.csv")
print("FRIST FIVE ROWS (head):")
print(full_df.head())
print()
print("LAST 3 ROWS (tail):")
print(full_df.tail(3))
print()
print("DATASET INFO:")
print(full_df.info())
#CLEAN DATA
print()
print("CLEANING DATA:")
print("ROWS WITH MISSING VALUES REMOVED (dropna()):")
clean_df = full_df.dropna()
print(clean_df.to_string())
print()
print("MISSING VALUES FILLED WITH 0 (fillna):")
filled_df = full_df.fillna(0)
print(filled_df.to_string())
print("print df.describe():")
print(filled_df.describe())
