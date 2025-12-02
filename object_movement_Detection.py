
import cv2  # pyright: ignore[reportMissingImports]
import imutils
import time

# Start camera
cam = cv2.VideoCapture(0)
time.sleep(1)

# Initialize variables
firstFrame = None
min_area = 500  # adjust sensitivity here

while True:
    ret, img = cam.read()
    if not ret:
        print("❌ Failed to grab frame.")
        break

    text = "✅ No movement"
    img = imutils.resize(img, width=800)
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (21, 21), 0)

    if firstFrame is None:
        firstFrame = blur
        continue

    # Frame difference
    frameDelta = cv2.absdiff(firstFrame, blur)
    thresh = cv2.threshold(frameDelta, 25, 255, cv2.THRESH_BINARY)[1]
    thresh = cv2.dilate(thresh, None, iterations=2)

    # Contour detection
    cnts = cv2.findContours(thresh.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    cnts = imutils.grab_contours(cnts)

    for c in cnts:
        if cv2.contourArea(c) < min_area:
            continue
        (x, y, w, h) = cv2.boundingRect(c)
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 0, 255), 2)
        text = "⚠️ Moving Object Detected"

    # Draw status text
    cv2.putText(img, text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0) if "No" in text else (0, 0, 255), 2)

    # Show result
    cv2.imshow("CameraFeed", img)

    key = cv2.waitKey(10)
    if key == ord("q"):
        break

    #  Update the first frame for next comparison
    firstFrame = blur

cam.release()
cv2.destroyAllWindows()
