import cv2
import numpy as np

fps = cv2.VideoCapture('data/jared_play01.mov').get(cv2.CAP_PROP_FPS)
data = np.loadtxt('data/jared_play01_feet.csv', delimiter=',', skiprows=1)
x = data[:, 1]
y = data[:, 2]

def report(name, x, y):
    steps = np.hypot(np.diff(x), np.diff(y))
    mph = steps * fps * 0.6818
    print(name, 'distance:', round(steps.sum(), 1), 'ft', 'top speed:', round(mph.max(), 1), 'mph', 'at frame', int(mph.argmax()))
    
window = np.ones(31) / 31
smooth_x = np.convolve(x, window, mode='valid')
smooth_y = np.convolve(y, window, mode='valid')

report('raw', x, y)
report('smooth', smooth_x, smooth_y)