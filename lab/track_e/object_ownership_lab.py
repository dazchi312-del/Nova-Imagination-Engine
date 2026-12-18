import copy


class Entity:
    def __init__(self, object_id, position):
        self.object_id = object_id
        self.position = position


robot = Entity("robot_001", 0.0)
current = {"robot_001": robot}

# Create two independent branches from the same initial state
branch_a = copy.deepcopy(current)
branch_b = copy.deepcopy(current)

# Mutate the robot in branch A only
branch_a["robot_001"].position = 0.5

# 1. Structural isolation assertions (catch shared references immediately)
assert branch_a is not current
assert branch_b is not current
assert branch_a is not branch_b
assert branch_a["robot_001"] is not current["robot_001"]
assert branch_b["robot_001"] is not current["robot_001"]
assert branch_a["robot_001"] is not branch_b["robot_001"]

# 2. Value assertions (confirm original and branch B were not mutated)
assert branch_a["robot_001"].position == 0.5
assert current["robot_001"].position == 0.0
assert branch_b["robot_001"].position == 0.0

assert branch_a["robot_001"] is not current["robot_001"]
assert branch_a["robot_001"].object_id == current["robot_001"].object_id

print("Original:", current["robot_001"].position)
print("Branch A:", branch_a["robot_001"].position)
print("Branch B:", branch_b["robot_001"].position)

