"""Step 3: Save one video frame as a picture.
We need a still image to click the court corners on."""
import cv2
video = cv2.VideoCapture('data/jared_play02.mov')
video.set(cv2.CAP_PROP_POS_FRAMES, 150)

#video = cv2.VideoCapture('data/jared_play03.mov')
#video.set(cv2.CAP_PROP_POS_FRAMES, 0)

#video.set(cv2.CAP_PROP_POS_FRAMES, 300) #used to compare to frame zero to see how much the camera moved or shifted during play
ok, frame = video.read()
print(ok, frame.shape)
cv2.imwrite('data/play01_frame300.png', frame)
#cv2.imwrite('data/play02_frame150.png', frame)
cv2.imwrite('data/play03_frame0.png', frame)
