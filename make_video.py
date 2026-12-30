"""Step 7: Make the final video.
Draws a ring at Jared's feet with his live speed."""
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

play = '03'
video = cv2.VideoCapture(f'data/jared_play{play}.mov')
fps = video.get(cv2.CAP_PROP_FPS)
data = np.loadtxt(f'data/jared_play{play}_feet.csv', delimiter=',', skiprows=1)

frames = data[:, 0]
every_frame = np.arange(frames[0], frames[-1] + 1)
x_feet, y_feet, x_pixel, y_pixel = [np.interp(every_frame, frames, data[:, i]) for i in range(1, 5)]

to_hoop = np.hypot(x_feet - 5.25, y_feet - 8)
font = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 28)
window = np.ones(31) / 31
smooth_x = np.convolve(x_feet, window, mode='valid')
smooth_y = np.convolve(y_feet, window, mode='valid')
mph = np.hypot(np.diff(smooth_x), np.diff(smooth_y)) * fps * 0.6818
mph = np.pad(mph, (15, 16), mode='edge')

width = int(video.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(video.get(cv2.CAP_PROP_FRAME_HEIGHT))
code = cv2.VideoWriter_fourcc(*'mp4v')
output = cv2.VideoWriter(f'data/jared_play{play}_final.mp4', code, fps, (width * 2, height * 2))

number = 0
while True:
    ok, frame = video.read()
    if not ok:
        break
    frame = cv2.resize(frame, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    if number < len(mph):
        x = int(x_pixel[number] * 2)
        y = int(y_pixel[number] * 2)
        cv2.ellipse(frame, (x, y), (50, 16), 0, 0, 360, (255, 170, 0), 4, cv2.LINE_AA)

        hold = number // 10 * 10
        label = f'{mph[hold]:.0f} mph   |   {to_hoop[hold]:.0f} ft'
        picture = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        draw = ImageDraw.Draw(picture)
        left, top, right, bottom = draw.textbbox((x, y + 50), label, font=font, anchor='mm')
        draw.rounded_rectangle((left - 18, top - 10, right + 18, bottom + 10), radius=20, fill=(20, 20, 20))
        draw.text((x, y + 50), label, font=font, fill='white', anchor='mm')
        frame = cv2.cvtColor(np.array(picture), cv2.COLOR_RGB2BGR)
    output.write(frame)
    number += 1

output.release()
print('saved', number, 'frames')