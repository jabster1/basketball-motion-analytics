"""Test: draw a top-down half court with Jared's path.
We'll add this map to the corner of the final video."""
import cv2
import numpy as np

play = '03'
size = 12
data = np.loadtxt(f'data/jared_play{play}_feet.csv', delimiter=',', skiprows=1)

def spot(x, y):
    return (int(x * size), int((y + 17) * size))

court = np.full((50 * size, 47 * size, 3), 30, np.uint8)
line = (200, 200, 200)
cv2.rectangle(court, spot(0, -17), spot(47, 33), line, 4)
cv2.rectangle(court, spot(0, 0), spot(19, 16), line, 2, cv2.LINE_AA)
cv2.circle(court, spot(19, 8), 6 * size, line, 2, cv2.LINE_AA)
cv2.circle(court, spot(5.25, 8), 9, (0, 140, 255), 3, cv2.LINE_AA)
cv2.line(court, spot(0, -14), spot(14.2, -14), line, 2)
cv2.line(court, spot(0, 30), spot(14.2, 30), line, 2)
arc = int(23.75 * size)
cv2.ellipse(court, spot(5.25, 8), (arc, arc), 0, -68, 68, line, 2, cv2.LINE_AA)

window = np.ones(31) / 31
smooth_x = np.convolve(data[:, 1], window, mode='valid')
smooth_y = np.convolve(data[:, 2], window, mode='valid')
path = np.array([spot(x, y) for x, y in zip(smooth_x, smooth_y)])
cv2.polylines(court, [path], False, (255, 170, 0), 5, cv2.LINE_AA)
cv2.circle(court, path[-1].tolist(), 11, (255, 255, 255), -1, cv2.LINE_AA)

cv2.imwrite(f'data/map_play{play}.png', court)
print('saved map')