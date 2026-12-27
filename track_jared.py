from ultralytics import YOLO
from pathlib import Path

clip = Path('data/jared_cropped_full.mov')
if not clip.is_file():
    raise SystemExit(f'Add authorized footage to {clip}')

model = YOLO('yolo11n.pt')
results = model.track(
    source=str(clip),
    tracker='bytetrack.yaml',
    classes=[0, 32],  # person, sports ball
    save=True,
    project='runs',
    name='baseline',
    stream=True,
    imgsz=1280,
)

for result in results:
    print(len(result.boxes))
