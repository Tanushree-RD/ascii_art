import cv2
from PIL import Image, ImageOps
import os
import sys

ASCII = " .:-=+*#%@"

def frame_to_ascii(frame, width=110):

    img = Image.fromarray(frame)
    img = ImageOps.autocontrast(img)
    img = img.convert("L")

    w, h = img.size
    ratio = h / w
    new_h = int(width * ratio * 0.5)

    img = img.resize((width, new_h))

    pixels = list(img.getdata())
    chars = "".join([ASCII[pixel * len(ASCII)//256] for pixel in pixels])

    ascii_img = [chars[i:i+width] for i in range(0, len(chars), width)]

    return ascii_img


cap = cv2.VideoCapture(0)

print("Press CTRL + C to quit")

try:
    while True:

        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        ascii_frame = frame_to_ascii(frame)

        os.system("cls")

        for line in ascii_frame:
            print(line)

except KeyboardInterrupt:
    print("\nExiting...")

cap.release()
sys.exit()