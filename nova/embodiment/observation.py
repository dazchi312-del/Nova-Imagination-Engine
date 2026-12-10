import copy


class Observation:
    def __init__(self, source, data, timestamp_ns, monotonic_ns):
        if not isinstance(source, str):
            raise TypeError("source must be a string")
        if not source.strip():
            raise ValueError("source cannot be empty")
        
        if not isinstance(data, dict):
            raise TypeError("data must be a dictionary or None")

        if not data:
            raise ValueError("data cannot be empty")

        if not isinstance(timestamp_ns, int):
            raise TypeError("timestamp_ns must be an integer")

        if timestamp_ns < 0:
            raise ValueError("timestamp_ns cannot be negative")

        if not isinstance(monotonic_ns, int):
            raise TypeError("monotonic_ns must be an integer")

        if monotonic_ns < 0:
            raise ValueError("monotonic_ns cannot be negative")

        
        
        self._source = source
        self._data = copy.deepcopy(data)
        self._timestamp_ns = timestamp_ns
        self._monotonic_ns = monotonic_ns

    @property
    def source(self):
        return self._source

    @property
    def data(self):
        return copy.deepcopy(self._data)

    @property
    def timestamp_ns(self):
        return self._timestamp_ns

    @property
    def monotonic_ns(self):
        return self._monotonic_ns