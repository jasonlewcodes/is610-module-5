import datetime

from app.calculator_memento import CalculatorMemento
from app.calculation import Calculation

def test_to_dict():
    calculation = Calculation(
            "Addition",
            1.0,
            1.0,
    )
    memento = CalculatorMemento([calculation])

    to_dict = memento.to_dict()

    assert to_dict['history'] == [calculation.to_dict()]
