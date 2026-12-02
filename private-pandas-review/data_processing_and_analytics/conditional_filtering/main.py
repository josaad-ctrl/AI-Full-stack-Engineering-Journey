import pandas as pd
def records(): return pd.DataFrame({"chemistry":[75,82,48],"mathematics":[72,88,60],"attendance":[90,95,70]},index=["A01","A02","A03"])
def high_performers(df): return df.loc[(df["chemistry"]>=70)&(df["mathematics"]>=80)]
def needs_support(df): return df.loc[(df["chemistry"]<50)|(df["attendance"]<80),["attendance"]]
def correct_score(df,student,score):
    if student not in df.index or not 0<=score<=100: raise ValueError("Invalid student or score")
    result=df.copy(); result.loc[student,"chemistry"]=score; return result
if __name__=="__main__": print(high_performers(records())); print(needs_support(records()))
