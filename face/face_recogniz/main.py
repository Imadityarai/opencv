import os 
import cv2 as cv
import numpy as np

people=['Ben Afflek','Elton John','Jerry SeinField','Madonna','Mindy Kaling']
DIR=r'C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\Faces\train'
features=[]
labels=[]
haar_cascade=cv.CascadeClassifier(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\face\face_recogniz\haar_face.xml")
def create_train():
    for person in people:
        path=os.path.join(DIR,person)
        label=people.index(person)
        print(path)
        print(label)
        for img in os.listdir(path):
            img_path=os.path.join(path,img)
            print(img_path)
            img_array=cv.imread(img_path)
            gray=cv.cvtColor(img_array,cv.COLOR_BGR2GRAY)
            faces_rect=haar_cascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=4)

            for (x,y,w,h) in faces_rect:
                faces_region=gray[y:y+w,x:x+h]
                resized_faces_region = cv.resize(faces_region, (100, 100))  # resize to uniform size
                features.append(resized_faces_region)
                labels.append(label)
create_train()
face_recognizer=cv.face.LBPHFaceRecognizer_create()
#training the recognizer
features=np.array(features)
labels=np.array(labels)
face_recognizer.train(features,labels)
face_recognizer.save("face_recognized.yml")
np.save("features.npy",features)
np.save("labels.npy",labels)
