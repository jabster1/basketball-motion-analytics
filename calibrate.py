"""Test: convert one position from pixels to feet.
Checks that the lane corners give a sensible spot on the court."""
import cv2
import numpy as np

pixels = np.float32([[356, 260], [733, 290], [647, 392], [223, 356]])
feet = np.float32([[0, 0], [19, 0], [19, 16], [0, 16]])

H, _ = cv2.findHomography(pixels, feet)

def to_feet(x, y):
    point = np.float32([[[x, y]]])
    return cv2.perspectiveTransform(point, H)[0][0]

x1, x2, y2 = 815.4, 857.3, 221.0
print(to_feet(733, 290))
print(to_feet((x1 + x2) / 2, y2))