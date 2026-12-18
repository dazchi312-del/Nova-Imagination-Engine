class Sensor:
    def __init__(self, reading):
        self.reading = reading

class Robot:
    def __init__(self, sensor):
        self.sensor = sensor

sensor = Sensor(2.0)
robot = Robot(sensor)

print(robot.sensor.reading)
print(type(robot.sensor))
print(robot.sensor is sensor)

# Independent experiment
sensor = Sensor(99.0)
print(sensor.reading)
print(robot.sensor.reading)