import motor
import time
import force_sensor
from hub import light_matrix
from hub import port

def display_greeting():
    number = 1
    while number < 4:
        light_matrix.write(str(number))
        time.sleep_ms(1000)
        number = number + 1

def display_local_time(execute):
    light_matrix.write(str(time.localtime))

def motor_velocity():
    return force_sensor.force(port.F) * 5

while(True):
    display_greeting()
    print(motor_velocity())

    motor.run(port.A, motor_velocity())
