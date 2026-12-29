import cv2

video = cv2.VideoCapture('data/jared_play01.mov')
video.set(cv2.CAP_PROP_POS_FRAMES, 300)
ok, frame = video.read()
print(ok, frame.shape)
cv2.imwrite('data/play01_frame300.png', frame)