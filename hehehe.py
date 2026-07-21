import cv2 as cv
import numpy as np



# image = np.full((512,512,3),(255,255,255),np.uint8)
# center = (image.shape[1]//2,image.shape[0]//2)

# cv.rectangle(image,center,(400,20),(0,255,0),-1)


# cv.imshow("c",image)


# image2 =np.full((512,512,3),(255,255,255),np.uint8)
# cv.circle(image2,(center),100,(0,255,0),-1)


# bitwise_or = cv.bitwise_or(image,image2)
# bitwise_not = cv.bitwise_not(image,image2)


# cv.imshow("f",bitwise_or)
# cv.imshow("n",bitwise_not)
# cv.imshow("",image2)
# cv.waitKey(0)
# cv.destroyAllWindows()




# img = cv.imread("god.jpg")
# u_r=np.array([131,63,255])
# l_r=np.array([0,0,179])
# mask = cv.inRange(img,l_r,u_r)
# result = cv.bitwise_and(img,img,mask=mask)

# cv.imshow("f",img)
# cv.imshow("n",mask)
# cv.imshow("",result)
# cv.waitKey(0)
# cv.destroyAllWindows()



# ---------------------------fucking work---------------------------
lego=cv.VideoCapture(0)

while (lego.isOpened()) :
    ret,frame = lego.read()
    
    
    
    u_r=np.array([35, 255, 255])
    l_r=np.array([15, 100, 100])
    mask = cv.inRange(frame,l_r,u_r)
    result_r = cv.bitwise_and(frame,frame,mask=mask)
    # cv.imshow("y",result_r)


    u_g=np.array([132,255,106])
    l_g=np.array([0,116,0])
    mask_g = cv.inRange(frame,l_g,u_g)
    result_g = cv.bitwise_and(frame,frame,mask=mask_g)
    # cv.imshow("g",result_g)


    u_b=np.array([255, 150, 100])
    l_b=np.array([100, 0, 0])
    mask_b = cv.inRange(frame,l_b,u_b)
    result_b = cv.bitwise_and(frame,frame,mask=mask_b)
    # cv.imshow("b",result_b)

    mask_result= mask | mask_g | mask_b
    result = cv.bitwise_and(frame,frame,mask=mask_result)
    cv.imshow("",result)



    
    if cv.waitKey(1) & 0xFF == ord('q'):
         break
    
lego.release()
cv.destroyAllWindows()   