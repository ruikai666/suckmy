import cv2 as cv 



c = cv.VideoCapture(0)
suckmy=cv.CascadeClassifier("haarcascade_frontalface_default.xml")
scale = 1.1
m = 3
while (c.isOpened()) :

    r,f = c.read()
    g = cv.cvtColor(f,cv.COLOR_BGR2GRAY)

    # scale = 1.1
    # m = 3
    find_face = suckmy.detectMultiScale(g,scale,m)
    if len(find_face) > 0 :
        x,y,w,h = find_face[0]
        print(find_face)
        cv.rectangle(f,(x,y),(x+w,y+h),(0,255,0),thickness=10)
        cv.imshow("",f)
        cv.waitKey(0)
        cv.destroyAllWindows()
    else :
        break
c.release()
cv.destroyAllWindows()   

