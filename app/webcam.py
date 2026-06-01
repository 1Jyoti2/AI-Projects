import cv2
from app.detect import detect_fire

def start_webcam():

    cap = cv2.VideoCapture(0)

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        output = detect_fire(frame)

        cv2.imshow("AI Fire Detection", output)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()

    cv2.destroyAllWindows()