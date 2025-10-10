""" contours is identifying and outlining the boundaries of objects in an image """
import cv2 as cv
import numpy as np
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\WIN_20250928_18_30_02_Pro.jpg")
img=img[int(img.shape[0]/4):int(img.shape[0]*4/4),int(img.shape[1]/4):int(img.shape[1]*3/4)]
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
canny=cv.Canny(img,125,175)
cv.imshow("gray",gray)
cv.imshow("canny",canny)
contours,heirarchies=cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)
print(len(contours))
#for showing contours
blank=np.zeros(img.shape,dtype='uint8')
cv.drawContours(blank,contours,-1,(0,0,255),2)
cv.imshow("contours",blank)
cv.imshow("canny",canny)
cv.waitKey(0)