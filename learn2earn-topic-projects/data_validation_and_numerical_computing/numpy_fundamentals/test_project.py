from data_validation_and_numerical_computing.numpy_fundamentals.main import summarize
import pytest
def test_axes():
    a=summarize([[70,80],[90,100]]); assert a["student_means"]==[75,95]; assert a["quiz_means"]==[80,90]; assert a["shape"]==(2,2); assert a["ndim"]==2
def test_invalid():
    with pytest.raises(ValueError): summarize([1,2])
