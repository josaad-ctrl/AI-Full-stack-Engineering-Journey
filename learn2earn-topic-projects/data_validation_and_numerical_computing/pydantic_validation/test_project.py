from data_validation_and_numerical_computing.pydantic_validation.main import Student
from pydantic import ValidationError
import pytest
def test_valid(): assert Student(student_id="A01",score=82).model_dump()=={"student_id":"A01","score":82}
def test_bounds():
    with pytest.raises(ValidationError): Student(student_id="A01",score=101)
def test_required():
    with pytest.raises(ValidationError): Student(score=75)
