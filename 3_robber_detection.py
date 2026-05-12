import cv2
import time

cap = cv2.VideoCapture("burgurlary.mp4")

frames = []
GAP = 5
frame_counter = 0

while True:
    ret, frame = cap.read()

    if not ret:
        print("no video captured")
        break
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    frames.append(gray)

    cv2.putText(frame, f"Frame count: {frame_counter}",(10,30),\
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    if len(frames) > GAP + 1:
        frames.pop(0)

    if len(frames) > GAP:
        diff = cv2.absdiff(frames[0], frames[-1])
        _, thresh = cv2.threshold(diff, 30, 255, cv2.THRESH_BINARY)
        contours, _ = cv2.findContours(thresh,cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        motion = False
        
        for c in contours:
            if cv2.contourArea(c) < 500:
                continue
            x,y,w,h = cv2.boundingRect(c)
            cv2.rectangle(frame, (x,y), (x + w, y + h), (0,255,0), 2)

            motion = True

        if motion:
            cv2.putText(frame, "Motion Detected", (10,60), \
            cv2.FONT_HERSHEY_SIMPLEX,1,(0,0,255),2)
            # cv2.imwrite(f"motion_frame_{frame_counter}.jpg", frame)
            print(f"saved: motion_frame_{frame_counter}.jpg")

        cv2.imshow("Motion Detection", frame)
        frame_counter += 1
        time.sleep(0.1)

        if cv2.waitKey(1) & 0xff == 27:
            break


cap.release()
cv2.destroyAllWindows()


        


    # if frame_counter % GAP == 1:
    #     gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    #     frames.append(gray)
    #     cv2.imshow(f"frame {frame_counter}",frame)
    #     cv2.waitKey(0)
        


        
    