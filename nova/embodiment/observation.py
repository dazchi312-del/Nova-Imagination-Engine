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

        self._validate_timestamp(timestamp_ns, "timestamp_ns")
        self._validate_timestamp(monotonic_ns, "monotonic_ns")
        self._source = source
        self._data = copy.deepcopy(data)
        self._timestamp_ns = timestamp_ns
        self._monotonic_ns = monotonic_ns           

    @staticmethod
    def _validate_timestamp(value, name):
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")
        if value < 0:
            raise ValueError(f"{name} cannot be negative")

    def to_dict(self):
        return {
            "source": self.source,
            "data": self.data,
            "timestamp_ns": self.timestamp_ns,
            "monotonic_ns": self.monotonic_ns
        }

    @classmethod
    def from_dict(cls, payload):
        if type(payload) is not dict:
            raise TypeError("payload must be a dictionary")
        
        required_keys = ["source", "data", "timestamp_ns", "monotonic_ns"]
        missing_keys = [key for key in required_keys if key not in payload]
        if missing_keys:
            raise KeyError(f"Missing required keys: {missing_keys}")
        extra_keys = [key for key in payload if key not in required_keys]
        if extra_keys:
            raise ValueError(f"Unexpected keys: {extra_keys}")
        
        return cls(
            source=payload["source"],
            data=payload["data"],
            timestamp_ns=payload["timestamp_ns"],
            monotonic_ns=payload["monotonic_ns"]
        )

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