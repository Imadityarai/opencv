import cv2 as cv
img=cv.imread(r"C:\Users\ar252\OneDrive\Documents\Desktop\opencv\photos\photos.png")
 #blurring uses kernel and give set average of several pixels to one and 
 #kernel moves over the entire image
average=cv.blur(img,(int(img.shape[0]/128),int(img.shape[1]/128)))
""" Uses a Gaussian kernel where pixels closer to the center have higher weight.
Mimics natural blurring more realistically. """
gauss_blur=cv.GaussianBlur(img,(3,3),0)
median_blur=cv.medianBlur(img,3)#only takes square kernel 
""" bilateral blurring is the most useful because other methods
 blur the images without considering the area whether it belongs
 to corner or center"""#it preserves the edges 
bilateral_blur=cv.bilateralFilter(img,7,15,15)
cv.imshow("img",img)
cv.imshow("median_blur",median_blur)
cv.imshow('average',average)
cv.imshow("bilateral_blur",bilateral_blur)
cv.waitKey(0)