import serial
import cv2
import numpy as np
import time

ser = serial.Serial('COM19',115200,timeout=1)

print("UART Connected")

img = cv2.imread('flower.png',0)

if img is None:
    print("Image not found")
    exit()

img = cv2.resize(img,(64,64))

print("Sending image...")

for y in range(64):
    for x in range(64):

        pixel = img[y,x]

        ser.write(bytes([pixel]))
        time.sleep(0.0005)

print("Receiving image...")

output = []

for i in range(64*64):

    data = ser.read()

    if len(data)>0:
        output.append(data[0])
    else:
        output.append(0)

edge = np.array(output,dtype=np.uint8).reshape(64,64)

# save image in same folder
cv2.imwrite("output.png",edge)

print("Output image saved as output.png")