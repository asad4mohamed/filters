import cv2
cam = cv2.VideoCapture(0)
filtermode = 0
filter_names = {
    0: "Crystal Clear",
    1: "Monochrome Muse",
    2: "Psychedelic Hue",
    3: "Color Science Lab",
    4: "Retro Reversal",
    5: "Alien Spectrum",
    6: "Jetstream Blaze",
    7: "Molten Glow",
    8: "Deep Sea Dream",
    9: "Lava Lens"
}
valid_keys = []
for i in range(0,10):
    digit_char = str(i)
    keycode = ord(digit_char)
    valid_keys.append(keycode)


while True:
    ret, frame = cam.read()
    output = frame.copy()
    if filtermode == 1:
        output = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        output = cv2.cvtColor(output, cv2.COLOR_GRAY2BGR)
    elif filtermode == 2:

        output = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        output = cv2.cvtColor(frame, cv2.COLOR_HSV2BGR)
    elif filtermode == 3:

        output = cv2.cvtColor(frame, cv2.COLOR_BGR2LUV)
        output = cv2.cvtColor(frame, cv2.COLOR_LUV2BGR)
    elif filtermode == 4:

        output = cv2.cvtColor(frame, cv2.COLOR_BGR2XYZ)
        output = cv2.cvtColor(output, cv2.COLOR_XYZ2BGR)
   
    elif filtermode == 5:

        output = cv2.cvtColor(frame, cv2.COLOR_BGR2HLS)
        output = cv2.cvtColor(output, cv2.COLOR_HLS2BGR)
    elif filtermode == 6:
        output = cv2.cvtColor(frame, cv2.COLOR_BGR2YUV)
        output = cv2.cvtColor(output, cv2.COLOR_YUV2BGR)
    elif filtermode == 7:
        output = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
        output = cv2.cvtColor(output, cv2.COLOR_RGBA2BGR)
    elif filtermode == 8:
        output = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
        output = cv2.cvtColor(output, cv2.COLOR_LAB2BGR)
    elif filtermode == 9:
        output = cv2.cvtColor(frame, cv2.COLOR_BGR2YCR_CB)
        output = cv2.cvtColor(output, cv2.COLOR_YCR_CB2BGR)



    cv2.imshow("filter",output)
    key = cv2.waitKey(1)

    if key == ord('q'):
        break
    elif key in valid_keys:
        filtermode = int(chr(key))

        
cam.release()
cv2.destroyAllWindows()

