import pytest
import json

from nova.embodiment.observation import Observation


def test_valid_observation():
    observation = Observation(
        source="simulator",
        data={"distance_m": 2.0},
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )

    assert observation.source == "simulator"
    assert observation.data == {"distance_m": 2.0}
    assert observation.timestamp_ns == 1_800_000_000_000_000_000
    assert observation.monotonic_ns == 500_000_000

def test_invalid_source_type():
    with pytest.raises(TypeError, match="source must be a string"):
        Observation(
            source=123,
            data={"distance_m": 2.0},
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_empty_source():
    with pytest.raises(ValueError, match="source cannot be empty"):
        Observation(
            source="",
            data={"distance_m": 2.0},
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_whitespace_source():
    with pytest.raises(ValueError, match="source cannot be empty"):
        Observation(
            source="   ",
            data={"distance_m": 2.0},
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_data_immutability():
    """Verify that modifying returned data doesn't affect internal state.
    
    Tests:
    1. Output protection: modifications to returned data don't affect internal state
    2. Input protection: modifications to source data after initialization don't affect internal state
    3. Property reassignment protection: source property cannot be reassigned
    """
    original_data = {"distance_m": 2.0, "angle_deg": 45.0}
    observation = Observation(
        source="sensor",
        data=original_data,
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    
    # Test 1: Output protection - Modify the returned data
    returned_data = observation.data
    returned_data["distance_m"] = 999.0
    returned_data["new_field"] = "malicious"
    
    # Verify internal state is unchanged
    assert observation.data == {"distance_m": 2.0, "angle_deg": 45.0}
    
    # Test 2: Input protection - Modify source data after initialization
    original_data["distance_m"] = 777.0
    original_data["tamper"] = True
    
    # Verify observation data is unchanged (independent copy)
    assert observation.data == {"distance_m": 2.0, "angle_deg": 45.0}
    
    # Test 3: Property reassignment protection - Verify properties are read-only
    with pytest.raises(AttributeError):
        observation.source = "hacked"
    
    with pytest.raises(AttributeError):
        observation.data = {"hacked": True}
    
    with pytest.raises(AttributeError):
        observation.timestamp_ns = 999_999_999_999_999_999
    
    with pytest.raises(AttributeError):
        observation.monotonic_ns = 999_999_999

def test_invalid_source_type_non_string():
    """Verify that various non-string types are rejected."""
    invalid_sources = [None, 123, 45.6, [], {}, object()]
    
    for invalid_source in invalid_sources:
        with pytest.raises(TypeError, match="source must be a string"):
            Observation(
                source=invalid_source,
                data={"distance_m": 2.0},
                timestamp_ns=1_800_000_000_000_000_000,
                monotonic_ns=500_000_000
            )

def test_newline_in_source():
    """Verify that sources containing only whitespace (including newlines) are rejected."""
    with pytest.raises(ValueError, match="source cannot be empty"):
        Observation(
            source="\n\t\r",
            data={"distance_m": 2.0},
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_nested_data_protection():
    """Protect nested dictionaries and lists from external modification."""
    original_data = {
        "coordinates": {"x": 1.0, "y": 2.0, "z": 3.0},
        "sensor_readings": [10, 20, 30],
        "metadata": {"timestamp": "2024-01-01", "flags": [True, False]}
    }
    observation = Observation(
        source="lidar",
        data=original_data,
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    
    # Modify nested structures in returned data
    returned_data = observation.data
    returned_data["coordinates"]["x"] = 999.0
    returned_data["sensor_readings"].append(999)
    returned_data["metadata"]["flags"].append(True)
    
    # Verify nested structures are unchanged
    assert observation.data["coordinates"]["x"] == 1.0
    assert observation.data["sensor_readings"] == [10, 20, 30]
    assert observation.data["metadata"]["flags"] == [True, False]
    
    # Also verify the original dict passed in wasn't affected
    assert original_data["coordinates"]["x"] == 1.0

def test_invalid_data_type():
    """Reject incorrect data types (must be dict)."""
    invalid_data_types = [
        "string_data",
        123,
        45.6,
        [1, 2, 3],
        (1, 2, 3),
        set([1, 2, 3]),
        object()
    ]
    
    for invalid_data in invalid_data_types:
        with pytest.raises(TypeError, match="data must be a dictionary"):
            Observation(
                source="sensor",
                data=invalid_data,
                timestamp_ns=1_800_000_000_000_000_000,
                monotonic_ns=500_000_000
            )

def test_empty_data():
    """Reject empty dictionaries as data."""
    with pytest.raises(ValueError, match="data cannot be empty"):
        Observation(
            source="sensor",
            data={},
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_preserve_unknown_reading():
    """Accept and preserve a None sensor reading for unknown/unavailable data."""
    observation = Observation(
        source="gps",
        data={"distance_m": None},
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    
    assert observation.source == "gps"
    assert observation.data == {"distance_m": None }
    assert observation.timestamp_ns == 1_800_000_000_000_000_000
    assert observation.monotonic_ns == 500_000_000

def test_none_data():
    with pytest.raises(TypeError):
        Observation(
            source="simulator",
            data=None,
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_invalid_timestamp_type():
    """Reject non-integer types for timestamp_ns, including Booleans."""
    invalid_timestamp_types = [
        "1800000000000000000",
        1_800_000_000_000_000_000.5,
        None,
        [],
        {},
        True,
        False,
        object()
    ]
    
    for invalid_timestamp in invalid_timestamp_types:
        with pytest.raises(TypeError, match="timestamp_ns must be an integer"):
            Observation(
                source="sensor",
                data={"distance_m": 2.0},
                timestamp_ns=invalid_timestamp,
                monotonic_ns=500_000_000
            )

def test_negative_timestamp():
    """Reject negative Unix timestamps."""
    with pytest.raises(ValueError, match="timestamp_ns cannot be negative"):
        Observation(
            source="sensor",
            data={"distance_m": 2.0},
            timestamp_ns=-1_800_000_000_000_000_000,
            monotonic_ns=500_000_000
        )

def test_invalid_monotonic_type():
    """Reject non-integer types for monotonic_ns, including Booleans."""
    invalid_monotonic_types = [
        "500000000",
        500_000_000.5,
        None,
        [],
        {},
        True,
        False,
        object()
    ]
    
    for invalid_monotonic in invalid_monotonic_types:
        with pytest.raises(TypeError, match="monotonic_ns must be an integer"):
            Observation(
                source="sensor",
                data={"distance_m": 2.0},
                timestamp_ns=1_800_000_000_000_000_000,
                monotonic_ns=invalid_monotonic
            )

def test_negative_monotonic():
    """Reject negative monotonic timestamps."""
    with pytest.raises(ValueError, match="monotonic_ns cannot be negative"):
        Observation(
            source="sensor",
            data={"distance_m": 2.0},
            timestamp_ns=1_800_000_000_000_000_000,
            monotonic_ns=-500_000_000
        )

def test_zero_timestamps():
    """Accept zero for both clocks."""
    observation = Observation(
        source="sensor",
        data={"distance_m": 2.0},
        timestamp_ns=0,
        monotonic_ns=0
    )
    
    assert observation.timestamp_ns == 0
    assert observation.monotonic_ns == 0

def test_to_dict_fields():
    """Verify that to_dict returns the correct fields."""
    observation = Observation(
        source="sensor",
        data={"distance_m": 2.0},
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    observation_dict = observation.to_dict()
    assert observation_dict["source"] == "sensor"
    assert observation_dict["data"] == {"distance_m": 2.0}
    assert observation_dict["timestamp_ns"] == 1_800_000_000_000_000_000
    assert observation_dict["monotonic_ns"] == 500_000_000

def test_to_dict_isolated():
    """Verify that modifying the dictionary returned by to_dict does not affect the original Observation."""
    observation = Observation(
        source="sensor",
        data={"distance_m": 2.0},
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    observation_dict = observation.to_dict()
    observation_dict["data"]["distance_m"] = 3.0
    assert observation.data["distance_m"] == 2.0

def test_from_dict_roundtrip():
    """Verify that an Observation can be round-tripped through to_dict and from_dict."""
    original_observation = Observation(
        source="sensor",
        data={"distance_m": 2.0},
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    observation_dict = original_observation.to_dict()
    new_observation = Observation.from_dict(observation_dict)
    assert new_observation.source == original_observation.source
    assert new_observation.data == original_observation.data
    assert new_observation.timestamp_ns == original_observation.timestamp_ns
    assert new_observation.monotonic_ns == original_observation.monotonic_ns

def test_from_dict_input_protection():
    """Verify that modifying the dictionary passed to from_dict does not affect the resulting Observation."""
    observation_dict = {
        "source": "sensor",
        "data": {"distance_m": 2.0},
        "timestamp_ns": 1_800_000_000_000_000_000,
        "monotonic_ns": 500_000_000
    }
    new_observation = Observation.from_dict(observation_dict)
    observation_dict["data"]["distance_m"] = 3.0
    assert new_observation.data["distance_m"] == 2.0

def test_from_dict_invalid_type():
    """Verify that from_dict raises a TypeError when passed a non-dictionary."""
    with pytest.raises(TypeError):
        Observation.from_dict("not a dictionary")

def test_from_dict_missing_keys():
    """Verify that from_dict raises a KeyError when required keys are missing."""
    incomplete_dict = {
        "source": "sensor",
        "data": {"distance_m": 2.0}
    }
    with pytest.raises(KeyError):
        Observation.from_dict(incomplete_dict)

def test_from_dict_extra_keys():
    """Verify that from_dict rejects extra keys in the input dictionary."""
    observation_dict = {
        "source": "sensor",
        "data": {"distance_m": 2.0},
        "timestamp_ns": 1_800_000_000_000_000_000,
        "monotonic_ns": 500_000_000,
        "extra_key": "extra_value"
    }
    with pytest.raises(ValueError):
        Observation.from_dict(observation_dict)

def test_from_dict_revalidates():
    """Verify that from_dict revalidates the input dictionary."""
    observation_dict = {
        "source": "sensor",
        "data": {"distance_m": 2.0},
        "timestamp_ns": 1_800_000_000_000_000_000,
        "monotonic_ns": 500_000_000
    }
    # Introduce an invalid value
    observation_dict["timestamp_ns"] = "invalid"
    with pytest.raises(TypeError):
        Observation.from_dict(observation_dict)
                     

def test_to_dict_nested_isolation():
    """Verify that modifying the dictionary returned by to_dict does not affect the original Observation."""
    original_observation = Observation(
        source="sensor",
        data={
            "position": {"x": 1.0, "y": 2.0},
            "readings": [10, 20,30],
            "metadata": {"confidence": 0.92, "status": None}
        }, 
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    observation_dict = original_observation.to_dict()
    observation_dict["data"]["position"]["x"] = 99.0
    observation_dict["data"]["readings"][0] = 999
    observation_dict["data"]["metadata"]["confidence"] = 0.0
    assert original_observation.data["position"]["x"] == 1.0
    assert original_observation.data["readings"][0] == 10
    assert original_observation.data["metadata"]["confidence"] == 0.92


def test_from_dict_nested_isolation():
    """Verify that modifying nested structures in the dictionary passed to from_dict does not affect the resulting Observation."""
    observation_dict = {
        "source": "sensor",
        "data": {
            "position": {"x": 1.0, "y": 2.0},
            "readings": [10, 20, 30],
            "metadata": {"confidence": 0.92, "status": None}    
        },
        "timestamp_ns": 1_800_000_000_000_000_000,
        "monotonic_ns": 500_000_000
    }
    new_observation = Observation.from_dict(observation_dict)
    observation_dict["data"]["position"]["x"] = 99.0
    observation_dict["data"]["readings"][0] = 999
    observation_dict["data"]["metadata"]["confidence"] = 0.0
    assert new_observation.data["position"]["x"] == 1.0
    assert new_observation.data["readings"][0] == 10
    assert new_observation.data["metadata"]["confidence"] == 0.92
    assert new_observation.data["metadata"]["status"] is None


def test_roundtrip_distinct_identity():
    """Verify that a round-trip through to_dict and from_dict produces a distinct Observation instance."""
    original_observation = Observation(
        source="sensor",
        data={"distance_m": 2.0},
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    observation_dict = original_observation.to_dict()
    new_observation = Observation.from_dict(observation_dict)
    assert new_observation is not original_observation
    assert new_observation.to_dict() == original_observation.to_dict()


def test_from_dict_flexible_data():
    """Verify that from_dict correctly handles flexible data formats."""
    payload = {
        "source": "lidar",
        "data": {
            "distance_m": None,
            "confidence": 0.92,
            "objects": ["ball", "wall"],
            "future_sensor_field": {"reading": 0.0}
        },
        "timestamp_ns": 1_800_000_000_000_000_000,
        "monotonic_ns": 500_000_000
    }
    observation = Observation.from_dict(payload)
    assert observation.data["distance_m"] is None
    assert observation.data["confidence"] == 0.92
    assert observation.data["objects"] == ["ball", "wall"]
    assert observation.data["future_sensor_field"]["reading"] == 0.0
    assert observation.to_dict() == payload

def test_json_roundtrip():
    """Verify that an Observation can be serialized to JSON and deserialized back correctly."""
    original_observation = Observation(
        source="sensor",
        data={
            "distance_m": 2.5,
            "valid": True,
            "sector_hits": [0, 3, 5],
            "fault": None,
        },
        timestamp_ns=1_800_000_000_000_000_000,
        monotonic_ns=500_000_000
    )
    observation_dict = original_observation.to_dict()
    json_text = json.dumps(
        observation_dict,
        allow_nan=False
    )
    restored_dict = json.loads(json_text)
    new_observation = Observation.from_dict(restored_dict)
    assert new_observation.to_dict() == original_observation.to_dict()





