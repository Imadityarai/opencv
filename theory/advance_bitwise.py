import cv2 as cv
import numpy as np
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png")
blank=np.zeros(img.shape,dtype="uint8")
rectangle=cv.rectangle(blank.copy(),(10,10),(200,200),(255,255,255),-1)
circle=cv.circle(blank.copy(),(250,250),140,(255,255,255),-1)
bitwise_xor=rectangle^circle
bitwise_and=rectangle&img#also used in bitmasking to take important values and delete the irrelevant items
bitwise_or=rectangle|circle
not_rect=~rectangle
cv.imshow("blank",blank)
cv.imshow("rectangle",rectangle)
cv.imshow("circle",circle)
cv.imshow("bitwise_xor",bitwise_xor)
cv.imshow("bitwise_and",bitwise_and)
cv.imshow("bitwise_or",bitwise_or)
cv.imshow("not_rect",not_rect)
cv.waitKey(0)
import matplotlib.pyplot as plt
arr=np.linspace(0,100,2)
plt.figure(figsize=(100,100))
plt.plot(arr,arr)
plt.show()