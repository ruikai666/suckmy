import cv2 as cv
import numpy as np

a=cv.VideoCapture(0)

while (a.isOpened()) :
    ret,frame = a.read()
    if ret == True:
        frame_resize = cv.resize(frame,fx=0.5,fy=0.5,dsize=(0,0),interpolation=cv.INTER_AREA)
        cv.imshow("VIDEO",frame_resize)
        if cv.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
a.release()
cv.destroyAllWindows()   
# 
# 
# img = cv.imread("OIP.webp")    
# img_crop=img[0:300,100:400]#[y,x]
# img_rotate=cv.rotate(img_crop,cv.ROTATE_180)
# print(img.shape)#[y,x,layer]
# cv.imshow("",img)
# cv.imshow("OIP.webp",img_crop)
# cv.imshow("1",img_rotate)
# cv.waitKey(0)
# cv.destroyAllWindows




# img = cv.imread("OIP.webp") 
# mat = np.float32([0.5,0,50],
#                  [0,0.5,200])
# rotate = cv.warpAffine(img,mat,(img.shape[1],img.shape[0]))
# rotate.imshow


#1
# img = cv.imread("OIP.webp") 
# mat = np.float32(([1,0,-90],
#                   [0,1,100]))
# dog = cv.warpAffine(img,mat,(474,694))
# cv.imshow("",dog)
# cv.waitKey(0)
# cv.destroyAllWindows


#2
# img = cv.imread("OIP.webp") 
# cat = cv.getRotationMatrix2D((237,347),27,1)
# dog = cv.warpAffine(img,cat,(474,694))
# cv.imshow("",dog)
# cv.waitKey(0)
# cv.destroyAllWindows


#3
# img = cv.imread("OIP.webp") 
# mat = np.float32(([2,0,0],
#                   [0,0.5,0]))
# dog = cv.warpAffine(img,mat,(474,694))
# cv.imshow("",dog)
# cv.waitKey(0)
# cv.destroyAllWindows


#4
# img = cv.imread("OIP.webp") 
# cat = cv.getRotationMatrix2D((474,694),92,1)
# mat = np.float32(([2,0,100],
#                   [0,1,0]))
# animal = cat + mat
# img_crop = cv.warpAffine(img,animal,(1000,1000))
# cv.imshow("",img_crop)
# cv.waitKey(0)
# cv.destroyAllWindows

#4.2
# img = cv.imread("OIP.webp") 
# cat = cv.getRotationMatrix2D((237,347),92,1)
# mat = np.float32(([2,0,100],
#                    [0,1,0]))
# step1 = cv.warpAffine(img,cat,(474,694))
# step2 = cv.warpAffine(step1,mat,(474,694))
# cv.imshow("",step2)
# cv.waitKey(0)
# cv.destroyAllWindows