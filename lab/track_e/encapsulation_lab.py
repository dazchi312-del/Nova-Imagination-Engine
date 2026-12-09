import copy


class Sensor:
    def __init__(self, data):
        if not isinstance(data, dict):
            raise TypeError("Data must be a dictionary.")
        if not data:
            raise ValueError("Data dictionary cannot be empty.") 
        self._data = copy.deepcopy(data)           

    @property
    def data(self):
        return copy.deepcopy(self._data)