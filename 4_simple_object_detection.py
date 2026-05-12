import cv2
from ultralytics import YOLO
import numpy as np
import time

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture("street.mp4")


while True:
    ret, frame = cap.read()
    if not ret:
        print("no frames to input")
        break
    # time.sleep(0.5)    
    frame_resized = cv2.resize(frame, (600,400))
    frame_blurred = cv2.GaussianBlur(frame_resized, (5,5),0)
    results = model(frame_blurred, classes=[0])
    annotated_image = results[0].plot()
    cv2.imshow("live camera", annotated_image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()