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

robot = DriveBase(motor_l, motor_r, 60, 151) # under-turn: increase; over-turns: decrease;
robot.settings(1000, 700, 600, 400)
robot.use_gyro(True)

print(f"Battery:", hub.battery.voltage(), "mV")
print(f"Starting angle:", hub.imu.heading())

### --- Program --- ###
# Wait for middle button
while Button.RIGHT not in hub.buttons.pressed():
    pass

hub.speaker.beep()

robot.straight(150)
robot.turn(90)
robot.straight(350)
hub.speaker.beep()
robot.straight(-350)
robot.turn(-90)
robot.straight(1500)
hub.speaker.beep()