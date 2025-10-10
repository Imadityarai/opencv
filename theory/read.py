import cv2 as cv
img=cv.imread(r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png')
cv.imshow('badge',img)
cv.waitKey(0)#without this image window is instantly closed
#Reading Videos
#capture =cv.VideoCapture('path')
""" while True:
    isTrue,frame=capture.read()
    cv.imshow('Video',frame)
    if cv.waitKey(20)&0xFF==ord('d'):
        break """
#capture.realese()
#cv.destroyAllWindows()
