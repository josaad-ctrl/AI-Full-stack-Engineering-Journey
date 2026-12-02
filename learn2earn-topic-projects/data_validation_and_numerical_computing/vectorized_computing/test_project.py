from data_validation_and_numerical_computing.vectorized_computing.main import analyze
import pytest
def test_broadcast(): assert analyze([[70,80],[90,60]],[2,3])=={"adjusted":[[72,83],[92,63]],"passes":[1,1]}
def test_mismatch():
    with pytest.raises(ValueError): analyze([[1,2]],[1])
