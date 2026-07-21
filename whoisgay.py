import cv2 as cv



c = cv.VideoCapture(0)
face_cascade=cv.CascadeClassifier("haarcascade_frontalface_default.xml")
def create_dataset(img,id,img_id):
    cv.imwrite("data/pic.%s.%s.jpg"%(id,img_id),img)

def draw_boundary(img,text):
    gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
    face_detect=face_cascade.detectMultiScale(gray,1.1,5)
    xywh = []
    for(x,y,w,h) in face_detect :
        cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
        cv.putText(img,text,(x-10,y-10),cv.FONT_HERSHEY_SIMPLEX,2,(0,0,255),3)
        xywh=[x,y,w,h]
    return img,xywh

def detect(img,img_id):
    img,xywh=draw_boundary(img,"face")
    id=5
    if len(xywh) ==4:
        result = img[xywh[1]:xywh[1]+xywh[3],xywh[0]:xywh[0]+xywh[2]]

        create_dataset(result,id,img_id)
    return img
img_id=1

while True:
    check,frame = c.read()
    frame = detect(frame,img_id)


    cv.imshow("output",frame)
    img_id += 1
    if cv.waitKey(1)&0xff ==ord("q"):
        break
c.release()
cv.destroyAllwindows()