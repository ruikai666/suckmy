import cv2 as cv

img = cv.imread("OIP.webp",1)
for i in range(img.shape[0]):
    for j in range(img.shape[1]):
        b=img[i,j,0]
        g=img[i,j,1]
        r=img[i,j,2]
        gray=(0.114*b+0.587*g+0.299*r)
        if gray >= 128:
            img[i,j] = [255,255,255]
        else:
            img[i,j] = [0,0,0]
cv.imshow("",img)
cv.waitKey(0)
cv.destroyAllWindows()



# cv.imwrite("OIP.jpg",img)



# cv.imshow("OIP.webp",img)
# cv.waitKey(0)
# cv.destroyAllWindows()