import cv2 as cv
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png")
cv.imshow("photo",img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
#threasholding is binarizing of the image where the values
# are either 0 or 1 
""" simple threasholding """
threashold,thresh=cv.threshold(gray,225,255,cv.THRESH_BINARY)#values greater than 225 are set to 255 else 0
cv.imshow("simple_threashold",thresh)
threashold,thresh=cv.threshold(gray,225,255,cv.THRESH_BINARY_INV)
cv.imshow("simple_threashold_inv",thresh)
""" adaptive threasholding """
adaptive_threash=cv.adaptiveThreshold(gray,255,cv.ADAPTIVE_THRESH_MEAN_C,cv.THRESH_BINARY,11,3)
cv.imshow("adaptive_threashold",adaptive_threash)
cv.waitKey(0)