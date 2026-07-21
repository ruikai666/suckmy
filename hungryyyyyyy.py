import cv2 as cv
import numpy as np


img = cv.imread("OIP.webp")
img = cv.resize(img, (700, 700))
position = []
 
 
canvas = img.copy()
 
drawing = False
start_point = None
end_point = None

def draw_ellipse_callback(event, x, y, flags, param):
    global drawing, start_point, end_point, canvas
 
    if event == cv.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)
        end_point = (x, y)
 
 
    elif event == cv.EVENT_MOUSEMOVE and drawing:
        end_point = (x, y)
 
        temp = canvas.copy()
 
        cx = (start_point[0] + end_point[0]) // 2
        cy = (start_point[1] + end_point[1]) // 2
        axes_x = abs(end_point[0] - start_point[0]) // 2
        axes_y = abs(end_point[1] - start_point[1]) // 2
 
        cv.ellipse(temp, (cx, cy), (axes_x, axes_y), 0, 0, 360, (0,255,0), 2)
        cv.imshow("clicked", temp)
 
    elif event == cv.EVENT_LBUTTONUP:
        drawing = False
        end_point = (x, y)
   
        if start_point and end_point:
            cx = (start_point[0] + end_point[0]) // 2
            cy = (start_point[1] + end_point[1]) // 2
            center = (cx, cy)
 
            axes_x = abs(end_point[0] - start_point[0]) // 2
            axes_y = abs(end_point[1] - start_point[1]) // 2
 
            if axes_x > 1 and axes_y > 1:
                color = tuple(np.random.randint(0, 256, 3).tolist())
                thickness = 6
 
            cv.ellipse(canvas, center, (axes_x, axes_y), 0, 0, 360, color, thickness)
 
 
        cv.imshow("clicked", canvas)
 
 
cv.imshow("clicked", img)
cv.setMouseCallback("clicked", draw_ellipse_callback)
 
cv.waitKey(0)
cv.destroyAllWindows()