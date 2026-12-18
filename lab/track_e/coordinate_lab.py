import math

positions = [
    0.0,
    -2.0,
    3.5,
    float("inf"),
    float("-inf"),
    float("nan"),
]

for position in positions:
    print(position, math.isfinite(position))


robot_position = 2.0
ball_position = -1.0

# Absolute positions (world-frame coordinates relative to origin 0.0)
robot_abs_position = robot_position
ball_abs_position = ball_position

# Relative displacement (signed: target minus reference)
ball_displacement_from_robot = ball_position - robot_position

# Distance (non-negative magnitude between the two points)
distance = abs(ball_displacement_from_robot)

print(f"Robot absolute position:             {robot_abs_position}")
print(f"Ball absolute position:              {ball_abs_position}")
print(f"Ball displacement relative to robot: {ball_displacement_from_robot}")
print(f"Distance between robot and ball:     {distance}")
