import pytest
from encapsulation_lab import Sensor


def test_input_protection():
    original = {"position": [2.0, 1.0]}
    sensor = Sensor(original)

    original["position"][0] = 99.0

    assert sensor.data["position"][0] == 2.0


def test_output_protection():
    original = {"position": [2.0, 1.0]}
    sensor = Sensor(original)

    snapshot = sensor.data
    snapshot["position"][0] = 50.0

    assert sensor.data["position"][0] == 2.0


def test_direct_mutation_attempt():
    original = {"position": [2.0, 1.0]}
    sensor = Sensor(original)

    sensor.data["position"][0] = 100.0

    assert sensor.data["position"][0] == 2.0

def test_invalid_data_type():
    with pytest.raises(TypeError):
        Sensor("invalid_data_type")
    
def test_empty_dictionary():
    with pytest.raises(ValueError):
        Sensor({})