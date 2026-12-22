import math


class ObjectState:
    """Represent a validated estimate of a tracked entity."""
    def __init__(
            self,
            object_id: str,
            position_m: int | float | None,
            confidence: int | float,
            observed_at_ns: int,
            estimated_at_ns: int,
            source: str,
    ) -> None:

        self._validate_identifier(object_id, "object_id")
        self._validate_identifier(source, "source")
        self._validate_position(position_m, "position_m")
        self._validate_confidence(confidence, "confidence")
        self._validate_timestamp(observed_at_ns, "observed_at_ns")
        self._validate_timestamp(estimated_at_ns, "estimated_at_ns")
        self._validate_temporal_order(observed_at_ns, estimated_at_ns)
        self._validate_uncertainty(position_m, confidence)
        self._object_id = object_id
        self._position_m = position_m
        self._confidence = confidence
        self._observed_at_ns = observed_at_ns
        self._estimated_at_ns = estimated_at_ns
        self._source = source

    @property
    def object_id(self) -> str:
        return self._object_id

    @property
    def position_m(self) -> int | float | None:
        return self._position_m

    @property
    def confidence(self) -> int | float:
        return self._confidence

    @property
    def observed_at_ns(self) -> int:
        return self._observed_at_ns

    @property
    def estimated_at_ns(self) -> int:
        return self._estimated_at_ns

    @property
    def source(self) -> str:
        return self._source

    @staticmethod
    def _validate_identifier(value, name: str) -> None:
        if type(value) is not str:
            raise TypeError(f"{name} must be a string")
        if not value.strip():
            raise ValueError(f"{name} cannot be empty or whitespace")

    @staticmethod
    def _validate_position(value, name: str) -> None:
        if value is None:
            return
        if type(value) not in (int, float):
            raise TypeError(f"{name} must be a number")
        if type(value) is float and not math.isfinite(value):
            raise ValueError(f"{name} cannot be NaN or infinite")

    @staticmethod
    def _validate_confidence(value, name: str) -> None:
        if type(value) not in (int, float):
            raise TypeError(f"{name} must be a number")
        if type(value) is float and not math.isfinite(value):
            raise ValueError(f"{name} cannot be NaN or infinite")
        if not (0 <= value <= 1):
            raise ValueError(f"{name} must be between 0 and 1")

    @staticmethod
    def _validate_timestamp(value, name: str) -> None:
        if type(value) is not int:
            raise TypeError(f"{name} must be an integer")
        if value < 0:
            raise ValueError(f"{name} cannot be negative")

    @staticmethod
    def _validate_temporal_order(observed_at_ns: int, estimated_at_ns: int) -> None:
        if observed_at_ns > estimated_at_ns:
            raise ValueError("observed_at_ns cannot be after estimated_at_ns")

    @staticmethod
    def _validate_uncertainty(position_m: int | float | None, confidence: int | float) -> None:
        if position_m is None and confidence != 0:
            raise ValueError("Unknown position requires zero confidence")