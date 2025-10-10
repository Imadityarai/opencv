import cv2 as cv
import numpy as np
img=cv.imread(r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png')
cv.imshow("img",img)
#translation
def translate(img,x,y):
    transMat=np.float32([[1,0,x],[0,1,y]])
    dim=(img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dim)
""" -x-->left
-y-->Up
x-->right
y-->down"""
translated_img=translate(img,-100,-100)
cv.imshow("translated",translated_img)
#Rotation
def rotate(img,angle,rotpoint=None):
    (height,width)=img.shape[:2]
    if rotpoint is None:
        rotpoint=(width//2,height//2)
    rotmat=cv.getRotationMatrix2D(rotpoint,angle,1.0)
    dim=(width,height)
    return cv.warpAffine(img,rotmat,dim)
rotated=rotate(img,-30)
cv.imshow("rotated",rotated)
#flipping
flip=cv.flip(img,0)
cv.imshow("flipped",flip)
#cropping
cropped=img[200:300,300:400]
cv.imshow("cropped",cropped)
cv.waitKey(0)