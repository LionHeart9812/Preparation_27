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
grabber = Motor(Port.D, positive_direction=Direction.CLOCKWISE)
color_sensor = ColorSensor(Port.E)
<<<<<<< HEAD
ultra_sensor = None
=======
ultra_sensor = UltrasonicSensor(Port.A)
>>>>>>> c3593520b79338a781487acaefe8f842b5907561
gyro = hub.imu
gyro.reset_heading(0)

robot = DriveBase(motor_l, motor_r, 60, 151) # under-turn: increase; over-turns: decrease;
robot.settings(800, 400, 600, 400)
robot.use_gyro(True)

print("--- Initalising --- ")
print(f"Battery:", hub.battery.voltage(), "mV")
print(f"Starting angle:", hub.imu.heading())
print(f"Color Reflection:", color_sensor.reflection())
<<<<<<< HEAD
=======
print(f"Ultra Distance:", ultra_sensor.distance())
>>>>>>> c3593520b79338a781487acaefe8f842b5907561
print("------------------------------")

# --- Functions --- #

def LineFollowerDistance(distance, speed = 200 , kp = 1 , debug=False):

    motor_r.stop()
    motor_l.stop()
    color_sensor_ref = color_sensor.reflection()


    while True:
        color_sensor_ref = color_sensor.reflection()
        #wallstance = ultra_sensor.distance()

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


def LineFollowerGyroDistance(distance, speed = 200 , kp = 1 , debug=False):
    motor_r.stop()
    motor_l.stop()
    color_sensor_ref = color_sensor.reflection()
    gyro.reset_heading(0)

    while True:
        color_sensor_ref = color_sensor.reflection()
        wall_distance = ultra_sensor.distance()

        if wall_distance <= distance:
            print(wall_distance, "mm")
            return

        else:
            if gyro.heading() < -8:
                error = color_sensor_ref - 40

                if direction < -10:
                    direction = 30
                else:
                    direction = error * kp


            elif gyro.heading() > 8:
                error = color_sensor_ref - 40

                if direction > 10:
                    direction = -30
                else:
                    direction = error * kp


            else:
                error = color_sensor_ref - 40
                direction = error * kp

            robot.drive(speed, direction)

            #DEBUG
            if debug:
                #print("Reflection:", color_sensor_ref, "Direction:", direction)
                print("Gyro Heading:", gyro.heading(), "Degrees")


### --- Program --- ###
# Wait for middle button
while Button.LEFT not in hub.buttons.pressed():
    pass

hub.speaker.beep()

<<<<<<< HEAD
LineFollower(distance=100, speed=200, kp=1, debug=True)
=======
robot.straight(50)
while color_sensor.reflection() <= 20:
    robot.drive(150, 0)

robot.stop()
robot.straight(70)
grabber.run_angle(500, 200, Stop.COAST)

robot.straight(-425)
robot.turn(-90)

robot.straight(1550)
robot.turn(90)
robot.straight(200)
grabber.run_angle(-500, 200)

robot.straight(-100)
robot.turn(30)
robot.straight(150)
grabber.run_angle(500, 200, Stop.COAST)

robot.straight(-125)
robot.turn(165)
robot.straight(325)
grabber.run_angle(-500, 200)
>>>>>>> c3593520b79338a781487acaefe8f842b5907561
