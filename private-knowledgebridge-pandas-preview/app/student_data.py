import pandas as pd

def records():
    return pd.DataFrame({"student_id":["A01","A02","A03"],"chemistry":[75,82,48],"mathematics":[72,88,60],"attendance":[90,95,70]}).set_index("student_id")
def report(df):
    subjects=["chemistry","mathematics"]
    high=df.loc[(df["chemistry"]>=70)&(df["mathematics"]>=80)]
    support=df.loc[(df["chemistry"]<50)|(df["attendance"]<80)]
    return {"student_count":int(len(df)),"subject_averages":df[subjects].mean().round(2).to_dict(),"high_performers":high.index.tolist(),"support_candidates":support.index.tolist()}
if __name__=="__main__": print(report(records()))
