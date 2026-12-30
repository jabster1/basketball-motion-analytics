"""Step 1: Find and track everyone in a clip.
Uses YOLO to find people and ByteTrack to give each one an ID.
Saves every box to a CSV, so we only run the slow part once."""
from ultralytics import YOLO
from pathlib import Path
import csv

clip = Path('data/jared_play03.mov')
if not clip.is_file():
    raise SystemExit(f'Add authorized footage to {clip}')

model = YOLO('yolo11n.pt')
results = model.track(
    source=str(clip),
    tracker='bytetrack.yaml',
    classes=[0],  # person only
    save=True,
    project='runs',
    name='baseline',
    stream=True,
    imgsz=1280,
    line_width=1,
)

with open(clip.with_suffix('.csv'), 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['frame', 'id', 'x1', 'y1', 'x2', 'y2', 'conf'])

    for frame, result in enumerate(results):
        if result.boxes.id is None:
            continue
        for box in result.boxes:
            x1, y1, x2, y2 = box.xyxy[0].tolist()
            writer.writerow([frame, int(box.id), x1, y1, x2, y2, float(box.conf)])
