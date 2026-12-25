from ultralytics import YOLO
from pathlib import Path

clip = Path('data/jared_clip.mov')
if not clip.is_file():
    raise SystemExit('Add authorized footage to data/jared_clip.mov')

model = YOLO('yolo11n.pt')
model.track(
    source=str(clip),
    tracker='bytetrack.yaml',
    classes=[0, 32],  # person, sports ball
    save=True,
    project='runs',
    name='baseline',
)