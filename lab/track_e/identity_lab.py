class Entity:
    def __init__(self, object_id, position):
        self.object_id = object_id
        self.position = position


first = Entity("ball_002", 1.5)
second = Entity("ball_001", 1.5)
third = Entity("ball_003", 2.0)

print(first is second)
print(first == second)
print(first.object_id == second.object_id)
print(first.position == second.position)
print(first is third)
print(first == third)
print(first.object_id == third.object_id)
print(first.position == third.position)