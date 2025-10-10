import numpy as np
import cv2 as cv

haar_cascade=cv.CascadeClassifier(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\haar_face.xml")
features=np.load(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\features.npy")
labels=np.load(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\labels.npy")
people=['Ben Afflek','Elton John','Jerry SeinField','Madonna','Mindy Kaling']

face_recognizer=cv.face.LBPHFaceRecognizer.create()
face_recognizer.read(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\face_recognized.yml")

img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\Faces\val\mindy_kaling\1.jpg")
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)

cv.imshow("gray",gray)

faces_rect=haar_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=4)
for (x,y,w,h) in faces_rect:
    faces_region=gray[y:y+h,x:x+w]
    resized_faces_region = cv.resize(faces_region, (100, 100))

    label,confidence=face_recognizer.predict(resized_faces_region)
    cv.putText(img, f"{people[label]} | Conf: {confidence:.2f}", (x, y-10),cv.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv.imshow("result",img)
    cv.waitKey(0)