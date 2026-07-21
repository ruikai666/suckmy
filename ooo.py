import cv2 as cv
import numpy as np
import datetime as dt

# image =np.zeros((512,512,3),np.uint8)
# center = (image.shape[1]//2,image.shape[0]//2)
# cv.line(image,(0,0),(511,511),(255,178,102),5)
# cv.arrowedLine(image,(center),(256,511),(255,178,102),5)
# cv.rectangle(image,(center),(400,20),(0,255,0),-1)
# cv.circle(image,(center),100,(0,255,0),1)
# cv.ellipse(image,(center),(200,50),0,0,360,(0,255,0),-1)
# cv.fillConvexPoly(image,np.array)
# cv.putText(image,"fuck you gay",(0,50),cv.FONT_HERSHEY_COMPLEX,1,(0,255,0))
# image2 = np.full((512,512,3),(255,255,255),np.uint8)
# cv.imshow("1",image)
# cv.imshow("2",image2)
# cv.waitKey(0)
# cv.destroyAllWindows()





















# ----------------------------house for gay----------------------------
image2 = np.full((1024,1024,3),(153,76,0),np.uint8)
center = (image2.shape[1]//2,image2.shape[0]//2)
np.random.seed()

for _ in range(1000):
    x = np.random.randint(-200, 1200)
    y = np.random.randint(-100, 1024)
    length = np.random.randint(15, 50)
    color=np.random.randint(60,181)
    g=(color,color,color)
    cv.circle(image2, (x, y), (length), g, -1)





for _ in range(1500):
    x = np.random.randint(-200, 1200)
    y = np.random.randint(-100, 1024)
    length = np.random.randint(15, 50)
    cv.line(image2, (x, y), (x - int(length * 0.4), y + length), (180,180,180), 1)

cv.ellipse(image2,(0,1023),(500,600),0,180,360,(0,76,153),-1)
cv.ellipse(image2,(1023,1023),(500,700),0,180,360,(0,76,153),-1)
cv.ellipse(image2,(512,1023),(500,900),0,180,360,(96,96,96),-1)
cv.rectangle(image2,(511-350,511-100),(600+250,600+300),(255,0,255),-1)
cv.line(image2,(100-50,1023),(924+50,1023),(255,255,0),100)
#door
cv.rectangle(image2,(511-150,700),(511-250,900),(0,102,204),-1)
cv.rectangle(image2,(511+150,700),(511+250,900),(0,102,204),-1)

#window
cv.rectangle(image2,(511+150,600),(511+200,550),(255,255,204),-1)
cv.rectangle(image2,(511-150,600),(511-200,550),(255,255,204),-1)
cv.rectangle(image2,(511,600),(511+50,550),(255,255,204),-1)
#roof
cv.fillPoly(image2,[np.array([[511-350,511-100],[511-175,511-300],[511,511-100]],dtype=np.int32)],(153,0,153))
cv.fillPoly(image2,[np.array([[511+340,511-100],[511+175,511-300],[511,511-100]],dtype=np.int32)],(153,0,153))



cv.imshow("gay house",image2)
cv.waitKey(0)
cv.destroyAllWindows
# ----------------------------house for gay----------------------------
# c = cv.VideoCapture(0)
# while (c.isOpened()) :
#     r,f = c.read()
#     y = f.shape[0]//2
#     x = f.shape[1]//2
#     center =(x,y)
#     cv.circle(f,center,50,(128,255,0),5)
#     cv.rectangle(f,(0,0),(f.shape[1],f.shape[0]),(255,255,204),20)
#     cv.line(f,(0,0),(f.shape[1],f.shape[0]),(0,0,255),10)
    
#     text = dt.datetime.now()
#     suck = (f"Live video :{text}")
#     cv.putText(f,suck,(20,20),cv.FONT_HERSHEY_COMPLEX,1,(0,255,0))
    
    
    
#     cv.imshow("Webcam", f)

#     if cv.waitKey(1) & 0xFF == ord('q'):
#         break
    
# c.release()
# cv.destroyAllWindows()   


 


