import numpy as np
from PIL import Image
import os
import cv2 as cv
import datetime as dt


c = cv.VideoCapture(0)
face_cascade=cv.CascadeClassifier("haarcascade_frontalface_default.xml")

def mark_attendance(name):
    now = dt.datetime.now()

    date = now.strftime("%Y-%m-%d")
    time = now.strftime("%H:%M:%S")

    with open("attendance.csv", "a") as f:
        f.write(f"{name},{date},{time}\n")

def detect(img,img_id,clf):
    img,xywh=draw_boundary(img,clf)

    if len(xywh) ==4:
        result = img[xywh[1]:xywh[1]+xywh[3],xywh[0]:xywh[0]+xywh[2]]

    return img

def draw_boundary(img,clf):
    gray = cv.cvtColor(img,cv.COLOR_BGR2GRAY)
    face_detect=face_cascade.detectMultiScale(gray,1.1,5)
    xywh = []
    students = {
    1: "Ruikai",
    2: "lew",
    3: "hashi",
    5: "zihan"}
    for(x,y,w,h) in face_detect :
        cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),5)
        # cv.putText(img,,(x-10,y-10),cv.FONT_HERSHEY_SIMPLEX,2,(0,0,255),3)
    #     students = {
    # 1: "Ruikai",
    # 2: "lew",
    # 3: "hashi",
    # 5: "zihan"
# }
        id,con = clf.predict(gray[y:y+h,x:x+w])
        confidence = int(100 * (1 - con / 300))
        confidence = max(0, min(confidence, 100))
        now = dt.datetime.now()
        current_time = now.strftime("%H:%M:%S")
        
        
        if con < 70:
            name = students.get(id, "Unknown")
            cv.putText(img, name,
                       (x, y-10),
                       cv.FONT_HERSHEY_SIMPLEX,
                       0.8,
                       (0,255,0),
                       2)
            cv.putText(img,
               f"Confidence: {confidence}%",
               (x+100, y-10),
               cv.FONT_HERSHEY_SIMPLEX,
               0.6,
               (255,255,0),
               2)

            cv.putText(img,
               current_time,
               (x, y+h+25),
               cv.FONT_HERSHEY_SIMPLEX,
               0.6,
               (255,255,255),
               2)
            
            mark_attendance(name)

        else:
            name = "Unknown"
            cv.putText(img,
                       "Unknown",
                       (x, y-10),
                       cv.FONT_HERSHEY_SIMPLEX,
                       0.8,
                       (0,0,255),
                       2)
        xywh=[x,y,w,h]
    return img,xywh

clf=cv.face.LBPHFaceRecognizer_create()
clf.read("trainner.xml")



while True:
    ret, frame = c.read()

    if not ret:
        break

    frame = detect(frame, 0, clf)

    cv.imshow("Attendance", frame)

    if cv.waitKey(1) & 0xFF == ord("q"):
        break

c.release()
cv.destroyAllwindows()