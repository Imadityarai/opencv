import cv2 as cv
img=cv.imread(r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png')
#cv.imshow('badge',img)

def rescaleFrame(frame,scale=0.75):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimensions=(width,height)
    return cv.resize(frame,dimensions,interpolation=cv.INTER_AREA)
nimg=rescaleFrame(img,scale=0.3)
cv.imshow('resized_badge',nimg)
cv.waitKey(0)
#for resolution change in video use 
#width=capture.set(width,3)
#height=capture.set(height,4)