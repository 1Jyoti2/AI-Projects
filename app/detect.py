from ultralytics import YOLO
import cv2
import os
from datetime import datetime

from app.alert import fire_alert
from app.config import *

model = YOLO(MODEL_PATH)

def detect_fire(frame):

    results = model(frame)

    annotated_frame = results[0].plot()

    boxes = results[0].boxes

    for box in boxes:

        confidence = float(box.conf[0])

        if confidence > CONFIDENCE_THRESHOLD:

            fire_alert()

            if SAVE_DETECTIONS:

                filename = datetime.now().strftime("%Y%m%d_%H%M%S.jpg")

                path = os.path.join(OUTPUT_FOLDER, filename)

                cv2.imwrite(path, annotated_frame)

    return annotated_frame