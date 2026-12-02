import pandas as pd
def records(): return pd.DataFrame({"chemistry":[75,82,48],"mathematics":[72,88,60]},index=["A01","A02","A03"])
def by_label(df): return df.loc["A01":"A02",["chemistry","mathematics"]]
def by_position(df): return df.iloc[0:2,0:2]
if __name__=="__main__": print(by_label(records())); print(by_position(records()))
