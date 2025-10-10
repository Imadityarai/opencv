import cv2 as cv
import numpy as np
#gradient show the variation in the color tones of image
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png")
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
 #laplacian
""" a Laplacian image is the output of applying the Laplacian operator to an image. 
This operator is used for edge detection 
and highlights regions of rapid intensity change in an image.
"""
lap=cv.Laplacian(gray,cv.CV_64F)
lap=np.uint8(np.absolute(lap))#because negative values also cames
cv.imshow("laplacian",lap)
#Sobel
sobelx=cv.Sobel(gray,cv.CV_64F,1,0)
sobely=cv.Sobel(gray,cv.CV_64F,0,1)
combined=cv.bitwise_or(sobelx,sobely)
#these are gradient over x and y
cv.imshow("sobelx",sobelx)
cv.imshow("sobely",sobely)
cv.imshow("combined",combined)
cv.waitKey(0)