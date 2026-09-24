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

robot = DriveBase(motor_l, motor_r, 60, 156)
robot.use_gyro(True)

### --- Program --- ###
robot.straight(5000)