import cv2
import numpy as np

canvas = np.zeros((500,500,3),dtype=np.uint8)

cv2.line(canvas, (0,0), (250,250),(0,255,0),2)
cv2.rectangle(canvas,(0,0), (250,250), (255,0,0),2)
cv2.putText(canvas,"this is a square with diagnal",(0,275)\
            ,cv2.FONT_HERSHEY_SIMPLEX,1,(255,255,255),1)
cv2.imshow("canvas", canvas)
cv2.waitKey(0)
cv2.destroyAllWindows()
