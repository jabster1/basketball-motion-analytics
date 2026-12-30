"""Step 2: Check one player's ID.
Lists missing frames, box width, and confidence.
Shows where the tracking stops being reliable, so we know the last frame to use."""
#script to check how many frames we are missing jared's id in in a clip
# in the play 03 he is missing his id for 13 frames out of 181 so a quarter of a second
import csv

with open('data/jared_play03.csv') as file:
    rows = [row for row in csv.DictReader(file) if row['id'] == '3']

frames = [int(row['frame']) for row in rows]
print('boxes:', len(frames), 'last frame:', frames[-1])
print('missing:', [f for f in range(frames[-1]) if f not in frames])

for row in rows[::10]:
    width = float(row['x2']) - float(row['x1'])
    print(row['frame'], 'width', round(width), 'conf', round(float(row['conf']), 2))