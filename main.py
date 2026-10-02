from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

hub = PrimeHub()

### --- Initialise --- ###
hub.speaker.beep()
hub.light.on(Color.GREEN)

# Motors & Sensors
motor_l = Motor(Port.F, Direction.COUNTERCLOCKWISE)
motor_r = Motor(Port.B, Direction.CLOCKWISE)
color_sensor = ColorSensor(Port.E)
ultra_sensor = UltrasonicSensor(Port.C)
gyro = hub.imu
gyro.reset_heading(0)

robot = DriveBase(motor_l, motor_r, 60, 151) # under-turn: increase; over-turns: decrease;
robot.settings(1000, 700, 600, 400)
robot.use_gyro(True)

print("--- Initalising --- ")
print(f"Battery:", hub.battery.voltage(), "mV")
print(f"Starting angle:", hub.imu.heading())
print(f"Color Reflection:", color_sensor.reflection())
print(f"Ultra Distance:", ultra_sensor.distance(), "mm")
print("------------------------------")

# --- Functions --- #

def LineFollower(distance, speed = 200 , kp = 1 , debug=False):

    motor_r.stop()
    motor_l.stop()
    color_sensor_ref = color_sensor.reflection()


    while True:
        color_sensor_ref = color_sensor.reflection()
        wall_distance = ultra_sensor.distance()

        if wall_distance <= distance:
            print(wall_distance, "mm")
            return

        else:
            error = color_sensor_ref - 40
            direction = error * kp

            robot.drive(speed, direction)

            #DEBUG
            if debug:
                print(f"Reflection:", color_sensor_ref, "Direction:", direction)


### --- Program --- ###
# Wait for middle button
while Button.LEFT not in hub.buttons.pressed():
    pass

hub.speaker.beep()

while True:
    LineFollower(distance=515, speed=300, kp=1.1)
    robot.turn(-180)
    LineFollower(distance=400, speed=300, kp=-1.1)