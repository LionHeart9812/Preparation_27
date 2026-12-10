from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor, ColorSensor, UltrasonicSensor, ForceSensor
from pybricks.parameters import Button, Color, Direction, Port, Side, Stop
from pybricks.robotics import DriveBase
from pybricks.tools import wait, StopWatch

motor_left = Motor(Port.F, Direction.COUNTERCLOCKWISE)
motor_right = Motor(Port.B, Direction.CLOCKWISE)
robot = DriveBase(motor_left, motor_right, 60, 151)
color_left = ColorSensor(Port.E)
color_right = ColorSensor(Port.A)

speed = 180


while True:
    reflection_left = color_left.reflection()
    reflection_right = color_right.reflection()
    error = reflection_left - reflection_right
    winkel = error * 2


    robot.drive(speed, winkel)





