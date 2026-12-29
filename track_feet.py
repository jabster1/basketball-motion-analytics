import cv2
import csv
import numpy as np

pixels = np.float32([[356, 260], [733, 290], [647, 392], [223, 356]])
feet = np.float32([[0, 0], [19, 0], [19, 16], [0, 16]])
to_court, _ = cv2.findHomography(pixels, feet)

jared = {}
with open('data/jared_play01.csv') as file:
    for row in csv.DictReader(file):
        if row['id'] == '9':
            x = (float(row['x1']) + float(row['x2'])) / 2
            y = float(row['y2'])
            jared[int(row['frame'])] = (x, y)

print(len(jared), 'frames')
print(jared[0])

video = cv2.VideoCapture('data/jared_play01.mov')
fps = video.get(cv2.CAP_PROP_FPS)
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
code = cv2.VideoWriter_fourcc(*'mp4v')
output = cv2.VideoWriter('data/jared_only.mp4', code, fps, (width, height))

number = 0
while True:
    ok, frame = video.read()
    if not ok:
        break
    if number in jared:
        x, y = jared[number]
        spot = (int(x), int(y))
        cv2.ellipse(frame, spot, (30, 10), 0, 0, 360, (0, 255, 0), 3)
        cv2.putText(frame, 'Jared', (spot[0] - 30, spot[1] + 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    output.write(frame)
    number += 1

output.release()
print('saved', number, 'frames')