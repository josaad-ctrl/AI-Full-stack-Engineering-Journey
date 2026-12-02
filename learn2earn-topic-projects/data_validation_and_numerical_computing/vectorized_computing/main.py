import numpy as np
def analyze(values, bonus, pass_mark=75):
    scores=np.asarray(values); bonus=np.asarray(bonus)
    if scores.ndim!=2 or not scores.size or bonus.shape!=(scores.shape[1],): raise ValueError("One bonus per quiz required")
    return {"adjusted":(scores+bonus).tolist(),"passes":(scores>=pass_mark).sum(axis=1).tolist()}
if __name__=="__main__": print(analyze([[70,80],[90,60]],[2,3]))
