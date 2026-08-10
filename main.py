Heres my current idea for the line follow code:

#Two sensor Line Follow
#follows a line created with blue tape
import motor
import runloop
from hub import port

import color_sensor
import color

async def main():
    #Port C: Right wheel
    #Port D: Left wheel
    #Port B: Right Color Sensor
    #Port F: Left Color Sensor

    speed = 200

    currentAction = 1
    #1- go straight
    #2- turn right in place
    #3- turn left in place

    while color_sensor.color(port.B) is not color.GREEN and color_sensor.color(port.F) is not color.GREEN:

        if color_sensor.color(port.B) is not color.BLUE and color_sensor.color(port.F) is not color.BLUE:
            #Go straight
            motor.run(port.D,speed)
            motor.run(port.C,-speed)
            currentAction = 1;
        elif color_sensor.color(port.B) is color.BLUE and color_sensor.color(port.F) is not color.BLUE:
            #Turn right in place
            motor.run(port.D,speed)
            motor.run(port.C,speed)
            currentAction = 2;
        elif color_sensor.color(port.B) is not color.BLUE and color_sensor.color(port.F) is color.BLUE:
            #Turn left in place
            motor.run(port.D,-speed)
            motor.run(port.C,-speed)
            currentAction = 3;
        elif color_sensor.color(port.B) is color.BLUE and color_sensor.color(port.F) is color.BLUE:
            #Keep doing what you were just doing until something changes
            #note: this definitely won't work at a T-shaped intersection. Idk what else to do there
            if currentAction == 1:
                motor.run(port.D,speed)
                motor.run(port.C,-speed)
            elif currentAction == 2:
                motor.run(port.D,speed)
                motor.run(port.C,speed)
            elif currentAction == 3:
                motor.run(port.D,-speed)
                motor.run(port.C,-speed)


    motor.stop(port.C)
    motor.stop(port.D)

runloop.run(main())