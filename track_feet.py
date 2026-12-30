"""Step 5: Turn Jared's position from pixels into feet.
Follows the camera movement, converts his position to a spot on the court,
and saves his path to a CSV plus a video with a ring at his feet."""
import cv2
import csv
import numpy as np

play = '03'
#play 01: jared_ids = ['9'], last_frame = 314
jared_ids = ['3']
last_frame = 181
pixels = np.float32([[375, 280], [709, 304], [634, 392], [256, 362]])
#pixels = np.float32([[356, 260], [733, 290], [647, 392], [223, 356]]) #for play01 frame images
feet = np.float32([[0, 0], [19, 0], [19, 16], [0, 16]])
to_court, _ = cv2.findHomography(pixels, feet)

jared = {}
with open(f'data/jared_play{play}.csv') as file:
    for row in csv.DictReader(file):
        if row['id'] in jared_ids and int(row['frame']) <= last_frame:
            x = (float(row['x1']) + float(row['x2'])) / 2
            y = float(row['y2'])
            jared[int(row['frame'])] = (x, y)

print(len(jared), 'frames')
print(jared[0])

video = cv2.VideoCapture(f'data/jared_play{play}.mov')
fps = video.get(cv2.CAP_PROP_FPS)
width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
code = cv2.VideoWriter_fourcc(*'mp4v')
output = cv2.VideoWriter(f'data/jared_play{play}_only.mp4', code, fps, (width, height))

#from match_camera.py helps calibrate the camera to see where the camera shifts and adjust coordinates with it
first = cv2.imread(f'data/play{play}_frame0.png')
mask = np.zeros(first.shape[:2], np.uint8)
mask[:, 120:1160] = 255
mask[515:565, 795:1100] = 0
mask[25:70, 950:1060] = 0

orb = cv2.ORB_create(5000)
points_a, desc_a = orb.detectAndCompute(first, mask)
matcher = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
path = []

number = 0
while True:
    ok, frame = video.read()
    if not ok:
        break
    if number in jared:
        x, y = jared[number]
        #second part of camera shift match match_camera.py
        points_b, desc_b = orb.detectAndCompute(frame, mask)
        matches = matcher.match(desc_b, desc_a)
        now = np.float32([points_b[m.queryIdx].pt for m in matches])
        start = np.float32([points_a[m.trainIdx].pt for m in matches])
        back, good = cv2.findHomography(now, start, cv2.RANSAC, 3)

        point = np.float32([[[x, y]]])
        court = cv2.perspectiveTransform(point, to_court @ back)[0][0]
        path.append([number, float(court[0]), float(court[1]), x, y])
        #label = f'{court[0]:.0f} ft, {court[1]:.0f} ft'
        to_hoop = np.hypot(court[0] - 5.25, court[1] - 8)
        label = f'{to_hoop:.0f} ft'
        spot = (int(x), int(y))
        cv2.ellipse(frame, spot, (30, 10), 0, 0, 360, (0, 255, 0), 3)
        cv2.putText(frame, label, (spot[0] - 30, spot[1] + 35),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    output.write(frame)
    number += 1

output.release()
print('saved', number, 'frames')

with open(f'data/jared_play{play}_feet.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['frame', 'x_feet', 'y_feet', 'x_pixel', 'y_pixel'])
    writer.writerows(path)

print('start', path[0])
print('end', path[-1])