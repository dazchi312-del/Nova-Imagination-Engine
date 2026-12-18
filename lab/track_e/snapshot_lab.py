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
    
before = Estimate("robot_001", 9.0)
after = Estimate(before.object_id, before.position + 9.5)
print(before.position, after.position)
print(before is after)  