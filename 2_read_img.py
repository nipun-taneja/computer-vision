# read image
import cv2 as cv

img = cv.imread("profile_pic.png")
# cv.imshow("amazon return qr code", img)


#resize
resized = cv.resize(img,(400,400))
# greyscale
grey = cv.cvtColor(resized, cv.COLOR_BGR2GRAY)
#blurring
blurred = cv.GaussianBlur(resized,(5,5),0)
blurred1 = cv.GaussianBlur(resized,(15,15),0)
blurred2 = cv.GaussianBlur(resized,(25,25),0)
blurred3 = cv.GaussianBlur(resized,(51,51),0)

#edges
edges = cv.Canny(resized, 100,200)


cv.imshow("Resized image", resized)
cv.imshow("Grey scale image", grey)
cv.imshow("blurred image 5*5", blurred)
cv.imshow("blurred image 15*15", blurred1)
cv.imshow("blurred image 25*25", blurred2)
cv.imshow("blurred image50*50", blurred3)
cv.imshow("image edges", edges)
cv.waitKey(0)
cv.destroyAllWindows()
# cv.imwrite('updated_profile_pic.JPEG', img)
