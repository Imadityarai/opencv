import cv2 as cv
import numpy as np
blank=np.zeros((500,500,3),dtype='uint8')
cv.imshow('Blank',blank)
#paint the image a certain color
blank[:]=0,255,0# for green
""" for red it is 0,0,255
for blue it is 255,0,0 """
#print(blank)
cv.imshow('Green',blank)
#1. paint the image a certain color
blank[200:300,300:400]=0,0,255
cv.imshow('Green in red',blank)
""" 
draw a rectagele cv.rectangle(blank,(0,0),(255,255),(0,255,0),thickness=2) 
to fill the green rectange we use cv.FILL or best is to use thickness=-1
similarly use circle just see the parameters"""
#remember that circle or rectangle are the void methods so make change on the passed image
cv.putText(blank,"hello my name is aditya",org=(255,255),color=(0,0,255),fontFace=cv.FONT_HERSHEY_SIMPLEX,fontScale=1,thickness=1)
cv.imshow("text on image",blank)
cv.waitKey(0)