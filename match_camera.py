"""Test: measure how the camera moved between two frames.
Checks the automatic result against corners clicked by hand. Change cv2 im read lines to correct images gen by save frame script"""
import cv2
import numpy as np

a = cv2.imread('data/play01_frame0.png')
b = cv2.imread('data/play01_frame300.png')

mask = np.zeros(a.shape[:2], np.uint8)
mask[:, 120:1160] = 255
mask[515:565, 795:1100] = 0
mask[25:70, 950:1060] = 0

orb = cv2.ORB_create(5000)
points_a, desc_a = orb.detectAndCompute(a, mask)
points_b, desc_b = orb.detectAndCompute(b, mask)

matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
matches = matcher.match(desc_a, desc_b)

from_a = np.float32([points_a[m.queryIdx].pt for m in matches])
to_b = np.float32([points_b[m.trainIdx].pt for m in matches])
move, good = cv2.findHomography(from_a, to_b, cv2.RANSAC, 3)

corners = np.float32([[[356, 260]], [[733, 290]], [[647, 392]], [[223, 356]]])
print(good.sum(), 'good matches')
print(cv2.perspectiveTransform(corners, move).round())