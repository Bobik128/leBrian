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
    await crane.moveTo(-0.034353, -0.517945, 88.55691, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:273d18bf5edcff0930bfbb55
    await crane.moveYawAndEnd(-53.095322, -89.312063, yaw_speed=42, end_speed=160, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d1d7a978f19a45c080a11bc
    await crane.moveExtendonTo(0.789866, speed=0.28, acceleration=config.default_extension_acceleration)  # @crane:1094c11601ec27e07e883b21
    await crane.moveYawAndEnd(-42.978276, 9.948618, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3253d1a03af035620712d579
    await crane.moveExtendonAndEnd(0.495381, 65.743828, extendon_speed=0.28, end_speed=50)  # @crane:d5f9d999cb8b5cfaff8c17e6
    await crane.moveYawAndEnd(-90.031826, 65.743828, yaw_speed=42, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:298375d67f5ccf84e602f487
    await helper.checkColor(0.395, 1)  # @crane:5ca26dc8d283a98a66eef772
    await crane.moveTo(-0.116069, -0.400961, 71.876535, yaw_speed=22, extendon_speed=0.15, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:ac1f99560a9b560271c45a1f

    await crane.moveTo(-0.075358, -0.321346, 82, yaw_speed=17, extendon_speed=0.1, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:b8c28a7a200fd592c4ff9f7d
    await crane.moveTo(-0.009433, -0.33249, 70, yaw_speed=25, extendon_speed=0.1, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:1d382e797c0ae044109d94b6
    await crane.moveTo(-0.092141, -0.359823, 90.701558, yaw_speed=25, extendon_speed=0.1, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:6bfd4e95583c56cb9abff9f8

    await crane.moveExtendonTo(0.47747, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:09e23af4731364c5bd138efc
    await crane.moveTo(-0.148899, -0.601424, -100, yaw_speed=28, extendon_speed=0.28, end_speed=180, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:9ce9f328abcbf05805ca4542
    await crane.moveYawTo(-79.929377, speed=32, acceleration=config.default_yaw_acceleration)  # @crane:1dc23a4b48d382bc11de6fbd
    # crane.endMotor.reset_angle(-90 * crane.END_RATIO)
    await crane.moveYawAndEnd(-68.47276, 20, yaw_speed=25, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:73c75efc3c0815b566d5e80b
    await crane.moveTo(-0.000444, -0.475913, 70, yaw_speed=25, extendon_speed=0.2, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:4bae22eab120a52c0cad9cde
    await helper.checkColor(0.395, 2)  # @crane:a166c5c26d93ed6f1581582e
    await crane.moveTo(-0.185129, -0.366017, 90, yaw_speed=25, extendon_speed=0.15, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:39c1fdb790a64628e9cc66bf
    await crane.moveTo(-0.185849, -0.333554, 80, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:000b309f0366cbdfa405ee84
    # await crane.moveExtendonTo(0.369436, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:0eb4dc959d35b966e17da4f5
    await crane.moveEndTo(60, speed=80, acceleration=config.default_end_acceleration)  # @crane:187278def4b0d7727f4bf0f2
    await crane.moveTo(-0.122165, -0.345626, 80, yaw_speed=25, extendon_speed=0.15, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:805412074688b2e7d49f3430
    await crane.moveExtendonTo(0.470154, speed=0.15, acceleration=config.default_extension_acceleration)  # @crane:ccb59e0ce8447a6bca6e6780
    await crane.moveYawAndEnd(-211.112849, 152, yaw_speed=42, end_speed=160, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:39761c05c2c4ebb530bcea79
    await crane.moveExtendonTo(0.989061, speed=0.29, acceleration=config.default_extension_acceleration)  # @crane:fcb844f0f975af9852ac19a2
    await crane.moveYawAndEnd(-203.961897, 180, yaw_speed=20, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:003808e626eb6c57b98717d0
    await crane.moveExtendonAndEnd(0.664876, 210, extendon_speed=0.3, end_speed=90)  # @crane:08e3deb8fadf4f431d75bbaa

    await crane.moveTo(-0.517716, 0.024483, 340, yaw_speed=config.default_yaw_speed, extendon_speed=config.default_extension_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:81e1d3d06c4ef816a16cac11
    await helper.checkColor(0.410, 3, the_specail_one=True)  # @crane:4864a0c647eb7f651a3fd322
    await crane.moveTo(-0.437793, -0.076145, 345, yaw_speed=29, extendon_speed=0.18, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:471d2725b0a2483805a290c8
    await crane.moveTo(-0.39487, -0.13936, 350, yaw_speed=config.default_yaw_speed, extendon_speed=0.12, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:c537da776879afc812d187df
    await crane.moveTo(-0.541173, -0.087546, 350, yaw_speed=25, extendon_speed=0.15, end_speed=60, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:f30608be8eacf46f300977f4


    await crane.moveTo(-0.603089, 0.559963, 120, yaw_speed=32, extendon_speed=0.18, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a1c48135b98c8df47ac6e28a
    await crane.moveYawAndEnd(-231.898631, 60, yaw_speed=28, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:0b992beda1241f8fa7da0e33
    await crane.moveTo(-0.46874, 0.220529, 60, yaw_speed=25, extendon_speed=0.28, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8dd42dfea7000005a3e45e3b
    await crane.moveExtendonTo(0.686433, speed=0.2, acceleration=config.default_extension_acceleration)  # @crane:a209afaefb012e5243dcc3e5
    await crane.moveYawAndEnd(-210.063651, -20, yaw_speed=30, end_speed=84, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:ddae2533d33cf8d2ba69c2a5
    await crane.moveExtendonTo(0.582248, speed=0.16, acceleration=config.default_extension_acceleration)  # @crane:ef2d98134c75cbab4d334907

    await crane.moveTo(-0.462897, 0.114738, -10, yaw_speed=25, extendon_speed=0.13, end_speed=50, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:51487457dc5d229527325323
    await crane.moveTo(-0.399253, 0.008598, -6, yaw_speed=25, extendon_speed=0.15, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:5c88ef4e574178ca1979b000
    await crane.moveExtendonTo(0.518532, speed=0.2, acceleration=config.default_extension_acceleration)  # @crane:0c72dd562fa4c6db9275cdeb

    await crane.moveTo(-0.026909, 0.362851, 65, yaw_speed=40, extendon_speed=0.16, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:21c0311e1cf161a5135c83c6

    await crane.moveExtendonAndEnd(0.63449, 90, extendon_speed=0.3, end_speed=70)  # @crane:38ce9c36cb323fbf531214e6
    await crane.moveYawAndEnd(-248.514978, 140, yaw_speed=25, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8bc7b5b09ca2bc5e27afbfd4

    await crane.moveTo(0.018153, 0.40088, 250, yaw_speed=30, extendon_speed=0.28, end_speed=100, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:8b0a90280444faca8dee4f98
    await helper.checkColor(0.395, 4)  # @crane:a684fe7e21cfe92710a3a2e7
    await crane.moveTo(-0.264842, 0.356422, 280, yaw_speed=36, extendon_speed=0.12, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:898feb4c8af18c9607477529
    await crane.moveYawAndEnd(-209.689829, 355, yaw_speed=30, end_speed=110, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:05a4da7d58404728adbad2c8
    await crane.moveExtendonTo(0.433121, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:491efa02824351f319ac2082

    await crane.moveYawAndEnd(-197.201934, 340, yaw_speed=30, end_speed=80, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:302f1bbcc7e68c6ca3f21435
    await crane.moveExtendonAndEnd(0.423355, 355, extendon_speed=0.22, end_speed=70)  # @crane:3777fa83a7d4d48a9870bcdc
    await crane.moveExtendonTo(0.4816, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:a6bef9b29cf3c1e3c782c541
    await crane.moveYawAndEnd(-279.903828, 450, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:7817b607afad094718b15e5f
    await crane.moveExtendonTo(0.620823, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:9212054b32294139551a0f12
    await crane.moveYawAndEnd(-306.108642, 430, yaw_speed=22, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:be50ac9615c7f0a4aa250451
    await crane.moveExtendonAndEnd(0.411011, 330, extendon_speed=0.28, end_speed=70)  # @crane:1a4f9091b638aa90216cc871
    await crane.moveExtendonTo(0.623087, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:0fd59a136df33ca3e57bf65c
    await crane.moveYawAndEnd(-315.982809, 230, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:99ff8974c2d7e9ee092b094c
    await crane.moveExtendonTo(0.535672, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:458f747f447340c41f3d190d
    await crane.moveTo(0.002409, 0.370989, 260, yaw_speed=25, extendon_speed=0.18, end_speed=90, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:a8383a819eedcb42077d603a
    await crane.moveTo(-0.135246, 0.367355, 255, yaw_speed=33, extendon_speed=0.04, end_speed=70, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:b37094f3013a242de4c71114
    await crane.moveYawAndEnd(-248.143734, 270, yaw_speed=19, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:3634572ad073be5ed5bfd7c9

    await crane.moveTo(-0.027496, 0.47084, 260, yaw_speed=config.default_yaw_speed, extendon_speed=0.1, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, extendon_acceleration=config.default_extension_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:d2b3186ee9b654255bfc0084
    await crane.moveYawAndEnd(-307.746545, 450, yaw_speed=config.default_yaw_speed, end_speed=120, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:89e1e07f14fd38726b2a7916
    await crane.moveExtendonTo(0.784119, speed=config.default_extension_speed, acceleration=config.default_extension_acceleration)  # @crane:6779b943cb34396aef0efbb7
    await crane.moveYawAndEnd(-329.857462, 400, yaw_speed=config.default_yaw_speed, end_speed=config.default_end_motor_speed, yaw_acceleration=config.default_yaw_acceleration, end_acceleration=config.default_end_acceleration)  # @crane:6c117fe1e4b0dd73f7410079
    await crane.moveExtendonAndEnd(0.441736, 300, extendon_speed=0.3, end_speed=90)  # @crane:b057f6f0d9fce03db3bc4e06

    print("Program finished")
    print(f"Total time: {time.time() - start_time:.2f} seconds")
