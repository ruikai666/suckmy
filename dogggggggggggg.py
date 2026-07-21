import cv2 as cv
import numpy as np


# img = np.zeros((512,512,3),np.uint8)

# def click_position(event,x,y,flages,param) :
#     if event == cv.EVENT_LBUTTONDOWN :
#         cv.putText(img,"suck my",(x,y),1,3,(0,0,2255),3)
#         cv.imshow("suck",img)

# cv.imshow("suck",img)

# cv.setMouseCallback("suck",click_position)
# cv.waitKey(0)
# cv.destroyAllWindows()

# img = cv.imread("OIP.webp",1)
# def click_position(event,x,y,flages,param) :
#     if event == cv.EVENT_LBUTTONDOWN:
#         b = img [y,x,0]
#         g = img [y,x,1]
#         r = img [y,x,2]
#         img_c = np.full((100,100,3),(b,g,g),dtype=np.uint8)
#         cv.imshow("c",img_c)
#         cv.imshow("cook",img)
       




# cv.imshow("cook",img)
# cv.setMouseCallback("cook",click_position)
# cv.waitKey(0)
# cv.destroyAllWindows()


# ---------------------fucking work ----------------------------



canvas = np.zeros((512,512,3),np.uint8)



def draw_ellipse_callback(event, x, y, flags, param):
    global drawing, start_point, end_point, canvas
 
    if event == cv.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)
        end_point = (x, y)
 
    elif event == cv.EVENT_MOUSEMOVE and drawing:
        end_point = (x, y)
 
    elif event == cv.EVENT_LBUTTONUP:
        drawing = False
        end_point = (x, y)
        if start_point and end_point:
            cx = (start_point[0] + end_point[0]) // 2
            cy = (start_point[1] + end_point[1]) // 2
            center = (cx, cy)
 
            axes_x = abs(end_point[0] - start_point[0]) // 2
            axes_y = abs(end_point[1] - start_point[1]) // 2
 
            if axes_x > 1 or axes_y > 1:
                color = tuple(np.random.randint(0, 256, 3).tolist())
                thickness = 6
                cv.ellipse(canvas, center, (axes_x, axes_y), 0, 0, 360, color, thickness)



cv.imshow("cook",canvas)
cv.setMouseCallback("cook",draw_ellipse_callback)
cv.waitKey(0)
cv.destroyAllWindows()