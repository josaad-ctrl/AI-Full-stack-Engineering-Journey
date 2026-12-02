import pandas as pd
def records(): return pd.DataFrame({"student":["A01","A02","A03"],"chemistry":[75,82,48],"mathematics":[72,88,60],"attendance":[90,95,70]}).set_index("student")
def explore(df):
    series=df["chemistry"]; frame=df[["chemistry"]]
    return {"series_shape":series.shape,"frame_shape":frame.shape,"columns":df.columns.tolist(),"chemistry_mean":float(series.mean())}
if __name__=="__main__": print(explore(records()))
