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

async def brick_1_place():
    await crane.moveTo(-0.050301, -0.411008, 10.951823, yaw_speed=46, extendon_speed=0.22, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:b694b05968c8c42863ad7781
    await crane.moveExtendonAndEnd(0.313732, 0.180831, extendon_speed=0.28, end_speed=60)  # @crane:2004ffa5211aac9442b1c37b
    await crane.moveExtendonTo(0.588068, speed=0.28, acceleration=config.default_extension_acceleration)  # @crane:c7827661e9f963ece18d50ff
    await crane.moveYawAndEnd(-90.827393, 90.13949, yaw_speed=30, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:62409dfba4bcb6fd9220d663
    await crane.moveExtendonTo(0.444219, speed=0.25, acceleration=config.default_extension_acceleration)  # @crane:b22d4d1672927d161edde1c3
    await crane.moveTo(0.072021, -0.4284, 82.655763, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:88e692fb71803ef533ec4aea
    await crane.moveTo(0.098764, -0.320378, 95, yaw_speed=25, extendon_speed=0.15, end_speed=50, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d527684b10c3d9077a9af77
    await crane.moveTo(0.129115, -0.329474, 100.315445, yaw_speed=25, extendon_speed=0.1, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:740c6782eea49264fef67d7f
    await crane.moveYawAndEnd(-75.172608, 71.27807, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration, timewait=0)  # @crane:0b74b51cb5cae95beb5ecc11
    await crane.moveYawTo(-80.380588, speed=25, acceleration=config.default_yaw_acceleration)  # @crane:ae2d4f4c6d153cb4c2aabcb3

async def brick_2_place(color_table: dict = None):
    await helper.checkColor(0.395, 1, color_table)  # @crane:5ca26dc8d283a98a66eef772
    await crane.moveTo(-0.116069, -0.400961, 71.876535, yaw_speed=22, extendon_speed=0.15, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:ac1f99560a9b560271c45a1f

    await crane.moveTo(-0.075358, -0.321346, 82, yaw_speed=17, extendon_speed=0.1, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:b8c28a7a200fd592c4ff9f7d
    await crane.moveTo(-0.009433, -0.33249, 70, yaw_speed=25, extendon_speed=0.1, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d382e797c0ae044109d94b6
    await crane.moveTo(-0.092141, -0.359823, 90.701558, yaw_speed=25, extendon_speed=0.1, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:6bfd4e95583c56cb9abff9f8

    await crane.moveExtendonTo(0.47747, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:09e23af4731364c5bd138efc

async def brick_3_place(color_table: dict = None):
    # start of brick 3
    await helper.checkColor(0.395, 2, color_table)  # @crane:a166c5c26d93ed6f1581582e
    await crane.moveTo(-0.185129, -0.366017, 90, yaw_speed=25, extendon_speed=0.15, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:39c1fdb790a64628e9cc66bf
    await crane.moveTo(-0.185849, -0.333554, 80, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:000b309f0366cbdfa405ee84
    # await crane.moveExtendonTo(0.369436, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:0eb4dc959d35b966e17da4f5
    await crane.moveEndTo(60, speed=80, acceleration=config.default_end_acceleration)  # @crane:187278def4b0d7727f4bf0f2
    await crane.moveTo(-0.103518, -0.34112, 80, yaw_speed=28, extendon_speed=0.15, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:805412074688b2e7d49f3430
    await crane.moveExtendonTo(0.470154, speed=0.15, acceleration=config.default_extension_acceleration)  # @crane:ccb59e0ce8447a6bca6e6780

    #end of brick 3

async def brick_4_place(color_table: dict = None, offset: float = 0):
    #Brick  start 4
    await helper.checkColor(0.410, 3, color_table, the_specail_one=True)  # @crane:4864a0c647eb7f651a3fd322
    await crane.moveTo(-0.437793, -0.076145, 350 + offset, yaw_speed=29, extendon_speed=0.18, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:471d2725b0a2483805a290c8
    await crane.moveTo(-0.38212, -0.152355, 350 + offset, yaw_speed=config.default_yaw_speed, extendon_speed=0.12, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:c537da776879afc812d187df
    await crane.moveTo(-0.541173, -0.087546, 350 + offset, yaw_speed=25, extendon_speed=0.15, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:f30608be8eacf46f300977f4
    # brick end 4

async def brick_5_place():
    # brick 5
    await crane.moveTo(-0.462897, 0.114738, -10, yaw_speed=25, extendon_speed=0.13, end_speed=50, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:51487457dc5d229527325323
    await crane.moveTo(-0.394689, 0.008912, -6, yaw_speed=25, extendon_speed=0.15, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:5c88ef4e574178ca1979b000
    await crane.moveExtendonTo(0.518532, speed=0.2, acceleration=config.default_extension_acceleration)  # @crane:0c72dd562fa4c6db9275cdeb
    #brick 5 end

async def brick_6_place(color_table: dict = None):
    # brick 6 start
    await crane.moveTo(0.018153, 0.40088, 250, yaw_speed=30, extendon_speed=0.28, end_speed=100, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8b0a90280444faca8dee4f98
    await helper.checkColor(0.395, 4, color_table)  # @crane:a684fe7e21cfe92710a3a2e7
    await crane.moveTo(-0.264842, 0.356422, 280, yaw_speed=36, extendon_speed=0.12, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:898feb4c8af18c9607477529
    await crane.moveYawAndEnd(-209.689829, 355, yaw_speed=30, end_speed=110, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:05a4da7d58404728adbad2c8
    await crane.moveExtendonTo(0.433121, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:491efa02824351f319ac2082

    await crane.moveYawAndEnd(-197.201934, 340, yaw_speed=30, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:302f1bbcc7e68c6ca3f21435
    await crane.moveExtendonAndEnd(0.395349, 355, extendon_speed=0.22, end_speed=70)  # @crane:3777fa83a7d4d48a9870bcdc
    await crane.moveExtendonTo(0.4816, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:a6bef9b29cf3c1e3c782c541
    # brick 6 end

async def brick_7_place():
    #brick 7 start
    await crane.moveTo(0.002409, 0.370989, 260, yaw_speed=25, extendon_speed=0.18, end_speed=90, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a8383a819eedcb42077d603a
    await crane.moveTo(-0.135246, 0.367355, 255, yaw_speed=33, extendon_speed=0.04, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:b37094f3013a242de4c71114
    await crane.moveYawAndEnd(-248.143734, 270, yaw_speed=19, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3634572ad073be5ed5bfd7c9
    #brick 7 end