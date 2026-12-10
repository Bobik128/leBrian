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

    await brick_1_place()    # @crane:bb975de3b5ddc224a442e05f

    await crane.moveTo(-0.034353, -0.517945, 88.55691, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:273d18bf5edcff0930bfbb55
    await crane.moveYawAndEnd(-53.095322, -89.312063, yaw_speed=42, end_speed=160, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d1d7a978f19a45c080a11bc
    await crane.moveExtendonTo(0.789866, speed=0.28, acceleration=config.default_extension_acceleration)  # @crane:1094c11601ec27e07e883b21
    await crane.moveYawAndEnd(-42.978276, 9.948618, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3253d1a03af035620712d579
    await crane.moveExtendonAndEnd(0.495381, 65.743828, extendon_speed=0.28, end_speed=50)  # @crane:d5f9d999cb8b5cfaff8c17e6
    await crane.moveYawAndEnd(-90.031826, 65.743828, yaw_speed=42, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:298375d67f5ccf84e602f487

    await brick_2_place(config.bricks_field_c)   # @crane:48c9b05a8557628b19ae015c

    await crane.moveTo(-0.148899, -0.601424, -100, yaw_speed=28, extendon_speed=0.28, end_speed=180, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:9ce9f328abcbf05805ca4542
    await crane.moveYawTo(-79.929377, speed=32, acceleration=config.default_yaw_acceleration)  # @crane:1dc23a4b48d382bc11de6fbd
    # crane.endMotor.reset_angle(-90 * crane.END_RATIO)
    await crane.moveYawAndEnd(-68.47276, 20, yaw_speed=25, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:73c75efc3c0815b566d5e80b
    await crane.moveTo(-0.000444, -0.475913, 70, yaw_speed=25, extendon_speed=0.2, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:4bae22eab120a52c0cad9cde
    
    await brick_3_place(config.bricks_field_c)  # @crane:d598c435f059edec22329adc

    await crane.moveYawAndEnd(-221.086637, 100, yaw_speed=55, end_speed=90, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:6eaf2f9493d41b0f9a6ffd4e
    await crane.moveTo(-0.441275, 0.64665, 100, yaw_speed=config.default_yaw_speed, extendon_speed=0.3, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:7961ebf71bdc7f0996f40fdb
    await crane.moveYawAndEnd(-222.016604, 160, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3b604bff318a4db910f74ea1
    await crane.moveTo(-0.518387, 0.013537, 210, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:c4794d2b3eb7ca65ea2033e6
    await crane.moveExtendonAndEnd(0.50198, 350, extendon_speed=0.3, end_speed=130)  # @crane:c87711d40f3b33b4fb3586a6

    await brick_4_place(config.bricks_field_c)   # @crane:b4e79adb6fd8e90738a27219
    
    await crane.moveYawAndEnd(-147.421603, 210, yaw_speed=42, end_speed=160, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:39761c05c2c4ebb530bcea79
    await crane.moveExtendonAndEnd(0.987825, 210, extendon_speed=0.3, end_speed=90)  # @crane:fd7db577a39f4a069baf04c3
    await crane.moveYawAndEnd(-159.242816, 180, yaw_speed=28, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:003808e626eb6c57b98717d0
    await crane.moveExtendonAndEnd(0.659671, 150, extendon_speed=0.3, end_speed=90)  # @crane:08e3deb8fadf4f431d75bbaa

    await crane.moveTo(-0.437684, 0.208749, 70, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:81e1d3d06c4ef816a16cac11
    await crane.moveExtendonTo(0.719153, speed=0.28, acceleration=config.default_extension_acceleration)  # @crane:a209afaefb012e5243dcc3e5
    await crane.moveYawAndEnd(-211.424712, -20, yaw_speed=30, end_speed=84, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:ddae2533d33cf8d2ba69c2a5
    await crane.moveExtendonTo(0.582248, speed=0.16, acceleration=config.default_extension_acceleration)  # @crane:ef2d98134c75cbab4d334907

    await brick_5_place()   # @crane:88fcba62feb845e2ed771fc4

    await crane.moveTo(-0.728127, 0.002388, 180, yaw_speed=40, extendon_speed=0.16, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:21c0311e1cf161a5135c83c6

    await crane.moveExtendonAndEnd(0.912349, 180, extendon_speed=0.3, end_speed=70)  # @crane:38ce9c36cb323fbf531214e6
    await crane.moveYawAndEnd(-169.597341, 200, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8bc7b5b09ca2bc5e27afbfd4
    await crane.moveExtendonAndEnd(0.592761, 300, extendon_speed=0.3, end_speed=90)  # @crane:92d85d54082640271bde7b27
    await crane.moveYawAndEnd(-269.55059, 250, yaw_speed=55, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:f367842e240abeaad1c914b6

    await brick_6_place(config.bricks_field_c)  # @crane:0db22056cbe3561a1d2abb3c

    await crane.moveTo(-0.687977, 0.211289, 540, yaw_speed=config.default_yaw_speed, extendon_speed=0.3, end_speed=180, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:595e1a0c4aa1cbb7d0616dc7
    await crane.moveExtendonAndEnd(0.987905, 540, extendon_speed=0.3, end_speed=90)  # @crane:b13584558c7cf83d4bb5afe3
    await crane.moveYawAndEnd(-209.171131, 490, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:db6926a196d635880cb8a505
    await crane.moveExtendonTo(0.514107, speed=0.3, acceleration=config.default_extension_acceleration)  # @crane:9212054b32294139551a0f12
    await crane.moveYawAndEnd(-305.938553, 370, yaw_speed=50, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:be50ac9615c7f0a4aa250451
    await crane.moveExtendonAndEnd(0.389366, 320, extendon_speed=0.22, end_speed=80)  # @crane:1a4f9091b638aa90216cc871
    await crane.moveExtendonTo(0.631938, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:0fd59a136df33ca3e57bf65c
    await crane.moveYawAndEnd(-315.982809, 230, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:99ff8974c2d7e9ee092b094c
    await crane.moveExtendonTo(0.535672, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:458f747f447340c41f3d190d
    
    await brick_7_place()  # @crane:cac4e117c286e44542615841

    await crane.moveTo(-0.027496, 0.47084, 260, yaw_speed=config.default_yaw_speed, extendon_speed=0.1, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:d2b3186ee9b654255bfc0084

    print("Program finished")
    print(f"Total time: {time.time() - start_time:.2f} seconds")
