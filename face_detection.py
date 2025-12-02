import cv2

# Load Haar cascade
haar_cascade = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# Start webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("❌ Webcam not accessible.")
    exit()

while True:
    ret, img = cap.read()
    if not ret:
        print("❌ Frame not captured.")
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = haar_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    # Draw rectangles and overlay message
    if len(faces) > 0:
        cv2.putText(img, "✅ FACE DETECTED", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    else:
        cv2.putText(img, "🔍 Looking for face...", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

    for (x, y, w, h) in faces:
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 3)

    cv2.imshow('Real-Time Face Detection', img)

    key = cv2.waitKey(10)
    if key == 27:  # ESC to exit
        break

cap.release()
cv2.destroyAllWindows()
