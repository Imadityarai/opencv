import cv2 as cv
import numpy as np
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\WIN_20231018_20_46_55_Pro.jpg")
img=img[int(img.shape[0]/4):,]
cv.imshow("img",img)
#face detection does n't depends on color channels so convert in grayscale
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("graay",gray)
haar_cascade=cv.CascadeClassifier(r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\haar_face.xml')
faces_rect=haar_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=3)
print(faces_rect)
for (x,y,w,h) in faces_rect:
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=1)
cv.imshow("detected_face",img)
cv.waitKey(0)
