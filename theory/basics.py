import cv2 as cv
img=cv.imread(r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png')
cv.imshow('badge',img)
#converting an image to grayscale 
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("grayed_image",gray)
#blurring an image
blur=cv.GaussianBlur(img,(7,7),cv.BORDER_DEFAULT)
cv.imshow("blurred_image",blur)
#edge cascade used to points out the edges(method is called canning)
edges=cv.Canny(img,125,175)
cv.imshow("edges",edges)
#Dilating the image which will smoothen the edge after canny and thicken it
dilated=cv.dilate(edges,iterations=1,kernel=(7,7))
cv.imshow("dilated",dilated)
#to get back to canny form use erdoding
eroded=cv.erode(dilated,kernel=(7,7),iterations=1)
cv.imshow("eroded",eroded)
cv.waitKey(0)