# Plane Fighter

A classic vertical shoot-'em-up built with Python and pygame-ce. 
This is a learning project: I re-implemented a tutorial game from scratch and refactored its code structure.

## Controls & Gameplay

- **Arrow keys / WASD**: move your plane (bullets fire automatically)
- **Bullet supply**: temporarily switches to double-barrel shots
- **Bomb supply**: stores bombs that clear all enemies on screen
- Enemy count and speed increase as your score grows
- Click the pause button in the top-right corner to pause

## Getting Started

Requires Python 3.10 or later.

```
git clone https://github.com/Calvin-JOR/plane-fighter.git
cd plane-fighter
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

(On macOS / Linux, activate the virtual environment with `source .venv/bin/activate`.)

## Refactoring Highlights

- Extracted shared base classes for bullets, supplies and enemies, with class attributes holding per-type settings, which removes duplicated code
- Reused bullets and enemies through object pooling instead of creating new objects repeatedly
- Drove level-up difficulty from a config table instead of repeated if/elif blocks
- Merged the three enemy types into one generic drawing and destruction routine

## Assets Disclaimer

The images (`images/`), sound effects (`sound/`) and font (`font/`) come from the original tutorial project. **All rights belong to their original authors.** 
They are included here for learning purposes only and not for any commercial use. If you are the rights holder and want them removed, 
please contact me and I will take them down promptly.

The source code is my own work.