"""Step 6: Measure distance and top speed.
Smooths Jared's path first, so small shakes in the box don't count as running."""
import cv2
import numpy as np

play = '03'
fps = cv2.VideoCapture(f'data/jared_play{play}.mov').get(cv2.CAP_PROP_FPS)
data = np.loadtxt(f'data/jared_play{play}_feet.csv', delimiter=',', skiprows=1)

frames = data[:, 0]
every_frame = np.arange(frames[0], frames[-1] + 1)
x = np.interp(every_frame, frames, data[:, 1])
y = np.interp(every_frame, frames, data[:, 2]) #interp predict missing frames of jared occlusion cases 

def report(name, x, y):
    steps = np.hypot(np.diff(x), np.diff(y))
    mph = steps * fps * 0.6818
    print(name, 'distance:', round(steps.sum(), 1), 'ft', 'top speed:', round(mph.max(), 1), 'mph', 'at frame', int(mph.argmax()))

window = np.ones(31) / 31
smooth_x = np.convolve(x, window, mode='valid')
smooth_y = np.convolve(y, window, mode='valid')

report('raw', x, y)
report('smooth', smooth_x, smooth_y)