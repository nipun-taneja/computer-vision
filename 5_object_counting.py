import cv2
from ultralytics import YOLO
import numpy as np

# capture or read video
cap = cv2.VideoCapture("street.mp4")

# assign pre trained model
model = YOLO("yolov8n.pt")

#uniqued ids for tracking
unique_ids = set()
while True:
    ret, frame = cap.read()
    

    if not ret:
        print("no input frame")
        break
    frame_resized = cv2.resize(frame, (600,400))
    results = model.track(frame_resized, classes=[2], persist=True, verbose =False)
    annotated_frame = results[0].plot()
    
    if results[0].boxes and results[0].boxes.id is not None:
        ids = results[0].boxes.id.numpy()
        for oid in ids:
            unique_ids.add(oid)
        
        cv2.putText(annotated_frame, f"count: {len(unique_ids)}", (10,30), cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)

    cv2.imshow("object counting", annotated_frame)

    if cv2.waitKey(1) == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
