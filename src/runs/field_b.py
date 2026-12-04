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
    print("progra BBBB")
    print("Press to prep")
    await brick.waitForPressWithGyroCheck()
    await crane.moveTo(0.759159, 0.008415, 0, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:abefd9ab22b26730240932d1
    await crane.moveTo(0.905596, 0.008276, 3.630909, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:f631dad89605d078b4dfab17
    
    print("Press to start")
    await brick.waitForPressWithGyroCheck()
    start_time = time.time()
    print("Program started")

    await crane.moveYawAndEnd(13.142028, 29.119761, yaw_speed=20, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:bc108c4c490cbc035a0b5ba8
    await crane.moveExtendonTo(0.745707, speed=0.29, acceleration=config.default_extension_acceleration)  # @crane:0cd6dfb4b3377bb69f0dd7ce
    await crane.moveExtendonAndEnd(0.516264, 180, extendon_speed=0.29, end_speed=150)  # @crane:96ef24109c93cd6d20885e88
    await crane.moveYawAndEnd(-51.845116, 100, yaw_speed=config.default_yaw_speed, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:4bbf442873ada6b71d3126dc


    await brick_1_place()

    await crane.moveTo(-0.034353, -0.517945, 88.55691, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:273d18bf5edcff0930bfbb55
    await crane.moveYawAndEnd(-53.095322, -89.312063, yaw_speed=42, end_speed=160, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d1d7a978f19a45c080a11bc
    await crane.moveExtendonTo(0.789866, speed=0.28, acceleration=config.default_extension_acceleration)  # @crane:1094c11601ec27e07e883b21
    await crane.moveYawAndEnd(-42.978276, 9.948618, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3253d1a03af035620712d579
    await crane.moveExtendonAndEnd(0.495381, 65.743828, extendon_speed=0.28, end_speed=50)  # @crane:d5f9d999cb8b5cfaff8c17e6
    await crane.moveYawAndEnd(-83.415623, 65.743828, yaw_speed=42, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:298375d67f5ccf84e602f487

    await brick_2_place(config.bricks_field_b)

    await crane.moveTo(0.456279, -0.356008, -30.209532, yaw_speed=35, extendon_speed=0.28, end_speed=180, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:9ce9f328abcbf05805ca4542
    await crane.moveExtendonTo(0.981859, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:1865cdddc6a8dc1ecb90a998

    # crane.endMotor.reset_angle(-90 * crane.END_RATIO)
    await crane.moveYawAndEnd(-23.065396, 13, yaw_speed=25, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:73c75efc3c0815b566d5e80b
    await crane.moveEndTo(151.951205, speed=110, acceleration=config.default_end_acceleration)  # @crane:ef053c7439084f0cfe4d7f4c
    await crane.moveTo(-0.000444, -0.475913, 70, yaw_speed=25, extendon_speed=0.2, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:4bae22eab120a52c0cad9cde
    
    await brick_3_place(config.bricks_field_b)

    await crane.moveYawAndEnd(-152.379823, -150, yaw_speed=42, end_speed=160, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:39761c05c2c4ebb530bcea79
    await crane.moveYawTo(-144.836506, speed=15, acceleration=config.default_yaw_acceleration)  # @crane:4cc925752d556b71b8e8bea5
    await crane.moveExtendonTo(0.837491, speed=0.29, acceleration=config.default_extension_acceleration)  # @crane:fcb844f0f975af9852ac19a2
    await crane.moveYawAndEnd(-129.446085, -70, yaw_speed=20, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:003808e626eb6c57b98717d0
    await crane.moveTo(-0.546104, -0.425501, -70, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a09b2a469d7a9649f4516c07
    await crane.moveExtendonAndEnd(0.662498, 50, extendon_speed=0.3, end_speed=90)  # @crane:08e3deb8fadf4f431d75bbaa

    await crane.moveTo(-0.517716, 0.024483, -20, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:81e1d3d06c4ef816a16cac11

    await brick_4_place(config.bricks_field_b, -360)

    await crane.moveTo(-0.965513, -0.215353, -200, yaw_speed=32, extendon_speed=0.28, end_speed=180, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a1c48135b98c8df47ac6e28a
    await crane.moveYawAndEnd(-152.656848, -90, yaw_speed=28, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:0b992beda1241f8fa7da0e33
    await crane.moveExtendonAndEnd(0.644889, -60, extendon_speed=0.3, end_speed=90)  # @crane:b0da7f062f0e69682b86ff96
    await crane.moveTo(-0.503372, 0.253409, -80, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:41e05d3400fa14f710f3186e
    await crane.moveTo(-0.456486, 0.274073, -90, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:5f3f6f120532e41b2f228cdc
    await crane.moveExtendonTo(0.757429, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:a5b50026022bf07c2d93637f
    await crane.moveYawAndEnd(-201.927715, 0, yaw_speed=config.default_yaw_speed, end_speed=100, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a4abb3863edc217b61e55b0d
    await crane.moveExtendonTo(0.588522, speed=0.26, acceleration=config.default_extension_acceleration)  # @crane:2389c0d9875588f31a8f620b
    
    await brick_5_place()  # @crane:8634b49db3f6e1ab80cf083c

    await crane.moveTo(0.17719, 0.282042, 65, yaw_speed=40, extendon_speed=0.16, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:21c0311e1cf161a5135c83c6

    await crane.moveExtendonAndEnd(0.63449, 60, extendon_speed=0.3, end_speed=70)  # @crane:38ce9c36cb323fbf531214e6
    await crane.moveYawAndEnd(-280.198281, 120, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8bc7b5b09ca2bc5e27afbfd4
    await crane.moveTo(0.123023, 0.458941, 140, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:dcef71a5ba3c0f783cee5985

    await brick_6_place(config.bricks_field_b)

    await crane.moveYawAndEnd(-307.75493, 455, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:7817b607afad094718b15e5f
    await crane.moveExtendonTo(0.783249, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:9212054b32294139551a0f12
    await crane.moveYawAndEnd(-328.130465, 400, yaw_speed=22, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:be50ac9615c7f0a4aa250451
    await crane.moveExtendonAndEnd(0.507347, 300, extendon_speed=0.28, end_speed=70)  # @crane:1a4f9091b638aa90216cc871
    await crane.moveExtendonTo(0.745652, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:0fd59a136df33ca3e57bf65c
    await crane.moveYawAndEnd(-339.108658, 200, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:99ff8974c2d7e9ee092b094c
    await crane.moveExtendonTo(0.602155, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:458f747f447340c41f3d190d
    
    await crane.moveTo(-0.001204, 0.366423, 260, yaw_speed=25, extendon_speed=0.18, end_speed=90, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a8383a819eedcb42077d603a
    await crane.moveTo(-0.127713, 0.349396, 255, yaw_speed=33, extendon_speed=0.04, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:b37094f3013a242de4c71114
    await crane.moveYawAndEnd(-248.143734, 270, yaw_speed=19, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3634572ad073be5ed5bfd7c9

    await crane.moveTo(-0.027496, 0.47084, 260, yaw_speed=config.default_yaw_speed, extendon_speed=0.1, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:d2b3186ee9b654255bfc0084
    
    print("Program finished")
    print(f"Total time: {time.time() - start_time:.2f} seconds")
