
#!/usr/bin/env python3

import time
import random

from ev3dev2.motor import MoveTank, OUTPUT_A, OUTPUT_B
from ev3dev2.sensor import INPUT_1, INPUT_2
from ev3dev2.sensor.lego import ColorSensor, UltrasonicSensor

tank_drive = MoveTank(OUTPUT_A, OUTPUT_B)
color_sensor = ColorSensor(INPUT_1)
ultrasonic = UltrasonicSensor(INPUT_2)

# ШІ: допомога з реалізацією медіанного фільтра
def get_distance():
    values = []

    for i in range(5):
        distance = ultrasonic.distance_centimeters
        distance = distance + random.randint(-3, 3)
        values.append(distance)

    values.sort()
    return values[2]


stan = "poshuk"

while True:

    if stan == "poshuk":
        tank_drive.on(20, 20)

        distance = get_distance()

        if distance < 25:
            tank_drive.off(brake=True)
            stan = "perevirka"

    elif stan == "perevirka":
        print("Перевірка кольору")

        distance = get_distance()

        if distance > 8:
            tank_drive.on(10, 10)
        else:
            tank_drive.off(brake=True)

            kolir = color_sensor.color
            print("Колір:", kolir)

            if kolir == 5:
                stan = "zupynka"
            else:
                stan = "obizd"

    elif stan == "obizd":
        print("Об'їзд")

        tank_drive.on(-20, -20)
        time.sleep(0.7)

        tank_drive.on(20, -20)
        time.sleep(0.7)

        tank_drive.off(brake=True)
        stan = "poshuk"

    elif stan == "zupynka":
        tank_drive.off(brake=True)
        print("Червоний куб знайдено!")
        break

    time.sleep(0.1)

tank_drive.off(brake=True)
