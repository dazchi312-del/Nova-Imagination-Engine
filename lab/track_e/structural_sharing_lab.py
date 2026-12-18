class Estimate:
    def __init__(self, object_id, position):
        self._object_id = object_id
        self._position = position

    @property
    def object_id(self):
        return self._object_id

    @property
    def position(self):
        return self._position


current = {
    "robot_001": Estimate("robot_001", 0.0),
    "obstacle_001": Estimate("obstacle_001", 0.8),
    "ball_001": Estimate("ball_001", 2.0),
}

# 1. Shallow copy the dict and replace ONLY the robot entry with a new Estimate
future = current.copy()
future["robot_001"] = Estimate("robot_001", 0.5)

try:
    future["obstacle_001"].position = 99.0
except AttributeError as error:
    print(error)
else:
    raise AssertionError("Public mutation was not rejected")

assert current["obstacle_001"].position == 0.8
assert future["obstacle_001"].position == 0.8
print("Future obstacle position:", future["obstacle_001"].position)


# 2. Verify the original robot remains at 0.0
assert current["robot_001"].position == 0.0
print("Original robot position:", current["robot_001"].position)

# 3. Verify the future robot is at 0.5
assert future["robot_001"].position == 0.5
print("Future robot position:  ", future["robot_001"].position)

# 4. Investigate obstacle identity across both worlds
print("Same robot instance?    ", current["robot_001"] is future["robot_001"])
assert current["obstacle_001"] is future["obstacle_001"]
print("Same obstacle instance? ", current["obstacle_001"] is future["obstacle_001"])

# 5. Investigate ball identity across both worlds
assert current["ball_001"] is future["ball_001"]
print("Same ball instance?     ", current["ball_001"] is future["ball_001"])