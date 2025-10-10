import cv2 as cv
img=cv.imread(r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png')
cv.imshow("img",img)
#BGR to grayscale
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)
#BGR to hsv
hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow("hsv",hsv)
#BGR to L*a*b
lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow("lab",lab)
""" the open cv plots the image in BGR format that is blue green red format but
the matplotlib plots the image in RGB format"""
#converting to rgb#also known as the inversion of colors
rgb=cv.cvtColor(img,cv.COLOR_BGR2RGB)
cv.imshow("rgb",rgb)
cv.waitKey(0)
""" the inverse conversion are possible but the interconversion 
are not possible without the help of BGR that is you can 
convert HSV to BGR but for converting from HSV to Grayscale needs
the help of BGR """
