"""Step 4: Click the 4 corners of the painted lane.
Prints their pixel positions, which we use to turn pixels into feet. Start at the top left and go clockwise."""
import cv2

#image = cv2.imread('data/play01_frame300.png')
#image = cv2.imread('data/play03_frame0.png')
image = cv2.imread('data/play02_frame150.png')


def on_click(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print(x, y)
        cv2.circle(image, (x, y), 3, (0, 255, 0), -1)
        cv2.imshow('corners', image)

cv2.imshow('corners', image)
cv2.setMouseCallback('corners', on_click)
cv2.waitKey(0)
cv2.destroyAllWindows()