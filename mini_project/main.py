import cv2 as cv
import numpy as np

cap=cv.VideoCapture(0)
imgtarget=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\WIN_20250928_18_30_02_Pro.jpg")
imgtarget=cv.resize(imgtarget,dsize=(250,250))
orb=cv.ORB_create(nfeatures=1000)
kp1,des1=orb.detectAndCompute(imgtarget,None)
#imgtarget=cv.drawKeypoints(imgtarget,kp1,None)
while True:
 success,webcam=cap.read()
 webcam=cv.resize(webcam,dsize=(250,250))
 #cv.imshow("photo",imgtarget)
 kp2,des2=orb.detectAndCompute(webcam,None)
 #webcam=cv.drawKeypoints(webcam,kp2,None)
 bf=cv.BFMatcher()
 matches=bf.knnMatch(des1,des2,k=2)
 good=[]
 for m,n in matches:
  if m.distance<0.75*n.distance:
   good.append(m)
 print(len(good))
 img_features=cv.drawMatches(imgtarget,kp1,webcam,kp2,good,None,flags=2)
 cv.imshow("matchfeature",img_features)
 cv.imshow('imgtarget',imgtarget)

 cv.imshow("webcam",webcam)
 cv.waitKey(0)