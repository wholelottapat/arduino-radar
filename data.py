import serial
import time

arduino = serial.Serial("COM9", 9600)
time.sleep(2)
# angle = 0
# direction = 1

def get_data():
    # global angle, direction
    #
    # distance = 100 + angle // 3
    #
    # current_angle = angle
    #
    # angle += direction
    #
    # if angle >= 180:
    #     direction = -1
    # elif angle <= 0:
    #     direction = 1
    #
    # return current_angle, distance

    data = arduino.readline().decode().strip()

    if "," not in data:
        return None, None

    angle, distance = data.split(",")

    return int(angle), int(distance)

# while True:
#     angle, distance = get_data()
#     print(f"Angle: {angle}°, Distance: {distance} cm")