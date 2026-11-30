from brian import *
from brian.sensors.EV3 import ColorSensorEV3
import brick
import time
import math
import asyncio
import pid
import sys
import crane
import config
import runs.default_field as default_field
import runs.field_a as field_a
import runs.field_b as field_b
import runs.field_c as field_c

runMotor: motors.Motor
extendon: sensors.EV3.TouchSensorEV3
ressetingRoller: bool = False
rollerStuck: bool = False
overBrick: bool = False

startTime: float

import brian.buttons as buttons
import brian.display as display

def menu(items):
    selected = 0

    buttons.knob.reset_absolute_rotation()
    last_position = buttons.knob.turned_to()

    def draw():
        display.clear_console()

        for i, item in enumerate(items):
            print(("> " if i == selected else "  ") + str(item))

    draw()

    while True:
        position = buttons.knob.turned_to()

        if position != last_position:
            selected = (selected + position - last_position) % len(items)
            last_position = position
            draw()

        if buttons.knob.is_pressed():
            buttons.knob.wait_for_release()
            display.clear_console()

            return items[selected]

        time.sleep(0.03)

async def main():
    global runMotor, frontButton, angleButton, startTime, overBrick


    selected = menu(["Default run", "Run A", "Run B", "Run C"])
    print("Selected:", selected)
    print("Starting main")
    pid.init(0,0,0,0,0,0)
    await brick.initColor(sensors.SensorPort.S4)
    await asyncio.sleep(1)
    print("Init gyro")
    await brick.waitForPress()
    await brick.initGyro(sensors.SensorPort.S3)
    print(brick.gyroAngle())

    print("Init crane")
    await brick.waitForPressWithGyroCheck()
    await asyncio.sleep(0.5)
    await crane.init(motors.MotorPort.A, motors.MotorPort.B, motors.MotorPort.C, sensors.SensorPort.S1)

    if selected == "Default run":
        await default_field.program()
    elif selected == "Run A":
        await field_a.program()
    elif selected == "Run B":
        await field_b.program()
    elif selected == "Run C":
        await field_c.program()

try:
    asyncio.run(main())
except Exception as error:
    sys.print_exception(error)
    raise