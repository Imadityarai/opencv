import cv2 as cv
import numpy as np
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png")
cv.imshow('Boston',img)
b,g,r=cv.split(img)
cv.imshow("b",b)
cv.imshow("g",g)
cv.imshow("r",r)
""" lighter color in channel photos represent that color is present
more in that region while darker represents that color is too far """
#merging the images
merged=cv.merge([b,g,r])
cv.imshow('merged',merged)
blank=np.zeros(img.shape[:2],dtype='uint8')
blue_blank=cv.merge([b,blank,blank])
cv.imshow("blank+blue",blue_blank)
cv.waitKey(0)
