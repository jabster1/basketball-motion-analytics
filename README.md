# Basketball Motion Analytics

![Jared McCain's path on three plays, drawn from above](court_paths.gif)

Measuring how an NBA player moves, using one broadcast video.

This project tracks Jared McCain through three fourth-quarter threes against the Houston Rockets (December 27, 2026), turns his position from pixels into feet on a real court, and checks the results against the NBA's own shot distances.

## Results

| Play | Top speed | Distance | My shot distance | NBA shot distance |
|---|---|---|---|---|
| 1. Step-back | 13 mph | 29 ft | 27 ft | 25 ft |
| 2. Pull-up in transition | 12 mph | 21 ft | 29 ft | 30 ft |
| 3. Corner three | 14 mph | 25 ft | 24 ft | 24 ft |

All three shot distances are within about 2 feet of the NBA's play-by-play. Speeds are estimates and have not been checked against official data. Distance is counted until he leaves the floor to shoot.

## How it works

1. **Find people:** YOLO11 detects everyone in each frame.
2. **Follow one player:** ByteTrack gives each person an ID.
3. **Calibrate the court:** the painted lane is always 19 by 16 feet, so its 4 corners turn pixels into feet (a homography).
4. **Cancel the camera movement:** ORB features are matched between frames.
5. **Measure:** the path is smoothed, then used for speed and distance.

## Scripts

| Order | Script | What it does |
|---|---|---|
| 1 | `track_jared.py` | Detects and tracks everyone |
| 2 | `check_id.py` | Checks where a player's ID is reliable |
| 3 | `save_frame.py` | Saves one frame as a picture |
| 4 | `pick_corners.py` | Click the 4 lane corners |
| 5 | `track_feet.py` | Converts his position to feet |
| 6 | `speed.py` | Distance and top speed |
| 7 | `make_video.py` | Video with the ring and live speed |

`calibrate.py`, `match_camera.py`, and `draw_map.py` are smaller tests used along the way.

## Getting started

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install ultralytics opencv-python pillow
python track_jared.py
```

Put your own video in `data/` and set its name at the top of each script.

## What I ran into

- **My laptop shut down.** The first version kept every frame in memory. Streaming the results fixed it.
- **Jumping looks like running.** The math assumes feet are on the floor, so shots are measured at the last frame before takeoff.
- **IDs switch.** When a referee passed in front of Jared, his ID moved to the referee.

## Limits

- One camera, so every measurement is an estimate.
- Less accurate far from the lane, where the court is calibrated.
- Player IDs and lane corners are picked by hand for each clip.

## Still to add

- Play 2 support in `track_feet.py` (the lane is off screen when the clip starts)
- Stopping the distance count at takeoff in `speed.py`
- The scripts that make the animated map and join the final video
- Defender separation

## Footage

[Reference plays: NBA on X](https://x.com/NBA/status/2137324121767727231)

Footage belongs to the NBA and is not included in this repository.