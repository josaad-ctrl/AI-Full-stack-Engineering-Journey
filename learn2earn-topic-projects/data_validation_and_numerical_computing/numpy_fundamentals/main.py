import numpy as np
def summarize(values):
    a=np.asarray(values)
    if a.ndim!=2 or not a.size: raise ValueError("Expected nonempty 2D matrix")
    return {"shape":a.shape,"ndim":a.ndim,"first":a[0,0].item(),"student_means":a.mean(axis=1).tolist(),"quiz_means":a.mean(axis=0).tolist()}
if __name__=="__main__": print(summarize([[70,80],[90,100]]))
