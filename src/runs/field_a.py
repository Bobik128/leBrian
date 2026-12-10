from brian import *
from brian.sensors.EV3 import ColorSensorEV3
import brick
import time
import math
import asyncio
import pid
import time
import sys
import crane
import config
import helper
from runs.universal_movements import brick_1_place, brick_2_place, brick_3_place, brick_4_place, brick_5_place, brick_6_place, brick_7_place

start_time: float = 0

async def program():
    print("Press to prep")
    await brick.waitForPressWithGyroCheck()
    await crane.moveTo(0.653836, -0.474913, 0, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:abefd9ab22b26730240932d1
    await crane.moveTo(0.834304, -0.527698, -17.50974, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:f631dad89605d078b4dfab17
    
    print("Press to start")
    await brick.waitForPressWithGyroCheck()
    start_time = time.time()
    print("Program started")

    await crane.moveYawAndEnd(-23.380305, -4.697505, yaw_speed=20, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:bc108c4c490cbc035a0b5ba8
    await crane.moveExtendonTo(0.758847, speed=0.29, acceleration=config.default_extension_acceleration)  # @crane:0cd6dfb4b3377bb69f0dd7ce
    await crane.moveExtendonAndEnd(0.691986, 57.987294, extendon_speed=0.29, end_speed=110)  # @crane:96ef24109c93cd6d20885e88

    await brick_1_place()  # @crane:c0d5218e49386daa15359e76

    await crane.moveTo(0.03194, -0.479738, 88.55691, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:373e99072d6505586e640fd9
    await crane.moveYawAndEnd(-17.074192, -20, yaw_speed=40, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a0f48c7924c18c656df4caf6
    await crane.moveExtendonTo(0.892351, speed=0.29, acceleration=config.default_extension_acceleration)  # @crane:5cbdb8734592e1616d6fa346
    await crane.moveYawAndEnd(-6.848259, 10, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:fd2ac19a822c9a95b47453e0
    await crane.moveExtendonAndEnd(0.753034, 90, extendon_speed=0.27, end_speed=120)  # @crane:d798c6dd0c8afaa228b1ba90
    await crane.moveTo(0.064606, -0.457889, 85, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:752e2cd8ec97d9fa75593396
    
    await brick_2_place(config.bricks_field_a)  # @crane:806b01ec0c19b6b98d0480c9

    await crane.moveTo(-0.226183, -0.366725, -120, yaw_speed=28, extendon_speed=0.3, end_speed=180, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:9ce9f328abcbf05805ca4542
    await crane.moveExtendonAndEnd(0.635038, -110, extendon_speed=0.3, end_speed=90)  # @crane:edf2951ac3c8db789a4ad364


    # crane.endMotor.reset_angle(-90 * crane.END_RATIO)
    await crane.moveYawAndEnd(-99.567415, -60, yaw_speed=25, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:73c75efc3c0815b566d5e80b
    await crane.moveTo(-0.005986, -0.529535, 70, yaw_speed=25, extendon_speed=0.2, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:4bae22eab120a52c0cad9cde

        
    
    await brick_3_place(config.bricks_field_a)   # @crane:c2422d6108014c712abe9ced

    await crane.moveTo(-0.151169, -0.497336, 88.55691, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:273d18bf5edcff0930bfbb55
    await crane.moveYawAndEnd(-177.391205, -200, yaw_speed=42, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d1d7a978f19a45c080a11bc
    await crane.moveExtendonTo(0.90431, speed=0.28, acceleration=config.default_extension_acceleration)  # @crane:1094c11601ec27e07e883b21
    await crane.moveYawAndEnd(-168.70294, -160, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3253d1a03af035620712d579
    await crane.moveExtendonAndEnd(0.612292, -90, extendon_speed=0.3, end_speed=90)    # @crane:004dac0ca6f240c2b5e5e88d
    await crane.moveYawAndEnd(-180.570075, -10, yaw_speed=config.default_yaw_speed, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:16f91542da2450bbe5ce2ed3
    
    await brick_4_place(config.bricks_field_a, -360)   # @crane:886a21c0f466b13421765560

    await crane.moveTo(-0.828673, -0.532849, 220, yaw_speed=32, extendon_speed=0.18, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a1c48135b98c8df47ac6e28a
    await crane.moveYawAndEnd(-160.363146, 190, yaw_speed=28, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:0b992beda1241f8fa7da0e33
    await crane.moveExtendonTo(0.929331, speed=0.27, acceleration=config.default_extension_acceleration)  # @crane:9571ef7725e72557cdaa5cfa
    await crane.moveTo(-0.46874, 0.220529, 60, yaw_speed=25, extendon_speed=0.28, end_speed=50, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=0.26, end_acceleration=config.default_end_acceleration)  # @crane:8dd42dfea7000005a3e45e3b
    await crane.moveExtendonTo(0.747958, speed=0.2, acceleration=config.default_extension_acceleration)  # @crane:a209afaefb012e5243dcc3e5
    await crane.moveYawAndEnd(-211.76166, -20, yaw_speed=30, end_speed=84, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:ddae2533d33cf8d2ba69c2a5
    await crane.moveExtendonTo(0.582248, speed=0.16, acceleration=config.default_extension_acceleration)  # @crane:ef2d98134c75cbab4d334907

    await brick_5_place()  # @crane:d5fdd124a71140e68e8ef605

    await crane.moveTo(-0.681617, 0.193714, 170, yaw_speed=40, extendon_speed=0.16, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:21c0311e1cf161a5135c83c6

    await crane.moveExtendonAndEnd(0.943157, 180, extendon_speed=0.3, end_speed=70)  # @crane:38ce9c36cb323fbf531214e6
    await crane.moveYawAndEnd(-188.437044, 190, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8bc7b5b09ca2bc5e27afbfd4
    await crane.moveExtendonAndEnd(0.556529, 320, extendon_speed=0.3, end_speed=90)  # @crane:514a5c3c801aae64c4f96739
    await crane.moveYawTo(-271.546122, speed=config.default_yaw_speed, acceleration=config.default_yaw_acceleration)  # @crane:d49b307bcd25640082725ce8

    await brick_6_place(config.bricks_field_a)   # @crane:7427f5520071b45ccd1a8d3c

    await crane.moveYawAndEnd(-278.90814, 455, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:7817b607afad094718b15e5f
    await crane.moveExtendonTo(0.620823, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:9212054b32294139551a0f12
    await crane.moveYawAndEnd(-306.108642, 430, yaw_speed=22, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:be50ac9615c7f0a4aa250451
    await crane.moveExtendonAndEnd(0.411011, 330, extendon_speed=0.28, end_speed=70)  # @crane:1a4f9091b638aa90216cc871
    await crane.moveExtendonTo(0.654589, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:0fd59a136df33ca3e57bf65c
    await crane.moveYawAndEnd(-315.982809, 230, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:99ff8974c2d7e9ee092b094c
    await crane.moveExtendonTo(0.535672, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:458f747f447340c41f3d190d
    
    await brick_7_place()   # @crane:7820e0edec00b93c36dacd05

    await crane.moveTo(-0.027496, 0.47084, 260, yaw_speed=config.default_yaw_speed, extendon_speed=0.1, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:d2b3186ee9b654255bfc0084
    """ await crane.moveYawAndEnd(-307.746545, 450, yaw_speed=config.default_yaw_speed, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:89e1e07f14fd38726b2a7916
    await crane.moveExtendonTo(0.784119, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:6779b943cb34396aef0efbb7
    await crane.moveYawAndEnd(-329.857462, 400, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:6c117fe1e4b0dd73f7410079
    await crane.moveExtendonAndEnd(0.441736, 300, extendon_speed=0.3, end_speed=90)  # @crane:b057f6f0d9fce03db3bc4e06
 """
    print("Program finished")
    print(f"Total time: {time.time() - start_time:.2f} seconds")
