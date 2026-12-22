import pytest

from nova.embodiment.object_state import ObjectState


def test_valid_object_state():
    state = ObjectState(
        object_id="ball_001",
        position_m=2.8,
        confidence=0.95,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_800_000_000,
        source="simulator",
    )

    assert state.object_id == "ball_001"
    assert state.position_m == 2.8
    assert state.confidence == 0.95
    assert state.observed_at_ns == 1_500_000_000
    assert state.estimated_at_ns == 1_800_000_000
    assert state.source == "simulator"

def test_invalid_object_id_type():
    with pytest.raises(TypeError):
        ObjectState(
            object_id=123,  # Invalid type
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_empty_object_id():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="",  # Empty string
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_whitespace_object_id():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="   ",  # Whitespace string
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_invalid_source_type():
    with pytest.raises(TypeError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source=123,  # Invalid type
        )

def test_empty_source():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="",  # Empty string
        )
def test_whitespace_source():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="   ",  # Whitespace string
        )

def test_valid_positions():
    state = ObjectState(
        object_id="ball_001",
        position_m=0.0,
        confidence=0.95,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_800_000_000,
        source="simulator",
    )
    assert state.position_m == 0.0

def test_unknown_positions():
    state = ObjectState(
        object_id="ball_001",
        position_m=None,
        confidence=0.0,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_800_000_000,
        source="simulator",
    )
    assert state.position_m is None
    assert state.confidence == 0.0

def test_invalid_position_type():
    with pytest.raises(TypeError):
        ObjectState(
            object_id="ball_001",
            position_m="invalid",  # Invalid type
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_nan_position():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=float("nan"),  # NaN value
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_infinite_position():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=float("inf"),  # Infinite value
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_valid_confidence():
    state = ObjectState(
        object_id="ball_001",
        position_m=2.8,
        confidence=0.95,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_800_000_000,
        source="simulator",
    )
    assert state.confidence == 0.95

def test_invalid_confidence_type():
    with pytest.raises(TypeError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence="invalid",  # Invalid type
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_confidence_out_of_range():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=1.5,  # Out of valid range
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_nan_confidence():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=float("nan"),  # NaN value
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )


def test_infinite_confidence():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=float("inf"),  # Infinite value
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_equal_timestamps():
    state = ObjectState(
        object_id="ball_001",
        position_m=2.8,
        confidence=0.95,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_500_000_000,  # Equal timestamps
        source="simulator",
    )
    assert state.observed_at_ns == state.estimated_at_ns

def test_zero_timestamps():
    state = ObjectState(
        object_id="ball_001",
        position_m=2.8,
        confidence=0.95,
        observed_at_ns=0,
        estimated_at_ns=0,  # Zero timestamps
        source="simulator",
    )
    assert state.observed_at_ns == state.estimated_at_ns

def test_invalid_observed_timestamp_type():
    with pytest.raises(TypeError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns="invalid",  # Invalid type
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_invalid_estimated_timestamp_type():
    with pytest.raises(TypeError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns="invalid",  # Invalid type
            source="simulator",
        )

def test_negative_observed_timestamp():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=-1,  # Negative timestamp
            estimated_at_ns=1_800_000_000,
            source="simulator",
        )

def test_negative_estimated_timestamp():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_500_000_000,
            estimated_at_ns=-1,  # Negative timestamp
            source="simulator",
        )

def test_reverse_temporal_order():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=2.8,
            confidence=0.95,
            observed_at_ns=1_800_000_000,
            estimated_at_ns=1_500_000_000,  # Observed after estimated
            source="simulator",
        )

def test_unknown_position_requires_zero_confidence():
    with pytest.raises(ValueError):
        ObjectState(
            object_id="ball_001",
            position_m=None,  # Unknown position
            confidence=0.5,  # Non-zero confidence
            observed_at_ns=1_500_000_000,
            estimated_at_ns=1_500_000_000,
            source="simulator",
        )

def test_unknown_position_accepts_integer_zero():
    state = ObjectState(
        object_id="ball_001",
        position_m=None,  # Unknown position
        confidence=0,  # Zero confidence
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_500_000_000,
        source="simulator",
    )
    assert state.position_m is None
    assert state.confidence == 0

def test_known_position_allows_zero_confidence():
    state = ObjectState(
        object_id="ball_001",
        position_m=2.8,  # Known position
        confidence=0,  # Zero confidence
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_500_000_000,
        source="simulator",
    )
    assert state.position_m == 2.8
    assert state.confidence == 0

def test_public_properties_are_read_only():
    state = ObjectState(
        object_id="ball_001",
        position_m=2.8,
        confidence=0.95,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_800_000_000,
        source="simulator",
    )
    for attr in ["object_id", "position_m", "confidence", "observed_at_ns", "estimated_at_ns", "source"]:
        with pytest.raises(AttributeError):
            setattr(state, attr, "new_value")

def test_replacement_preserves_original_state():
    original_state = ObjectState(
        object_id="ball_001",
        position_m=2.8,
        confidence=0.95,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_500_000_000,
        source="simulator",
    )
    replacement_state = ObjectState(
        object_id="ball_001",
        position_m=2.9,
        confidence=0.90,
        observed_at_ns=1_500_000_000,
        estimated_at_ns=1_800_000_000,
        source="simulator",
    )
    assert original_state.object_id == replacement_state.object_id
    assert original_state.position_m != replacement_state.position_m
    assert original_state.confidence != replacement_state.confidence
    assert original_state.observed_at_ns == replacement_state.observed_at_ns
    assert original_state.estimated_at_ns != replacement_state.estimated_at_ns
    assert original_state.source == replacement_state.source