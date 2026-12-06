# Angry Birds: 2 Player

A two-player, turn-based take on Angry Birds, built with Python and Pygame. Each player gets a slingshot and a fortress made of wood, ice and stone. Take turns flinging birds across the screen, and the first player to flatten the other's fortress wins.

## How to play

1. Type in both player names on the menu and hit **Start**.
2. One player is picked at random to go first.
3. On your turn, click and drag the bird back on your slingshot. A dotted arc shows where it will land.
4. Let go to launch. Then it's the other player's turn.
5. Destroy every block in your opponent's fortress to win.

**Controls**

| Input | Action |
|-------|--------|
| Mouse drag + release | Aim and launch the bird |
| `Esc` | Go back to the main menu |

## The birds

Each player gets all four birds in a shuffled order, and the set reshuffles when you run out. Every bird is strong against one material:

| Bird | Best against |
|------|--------------|
| Red | Equal damage on everything |
| Chuck (yellow) | Wood |
| Blue | Ice |
| Bomb (black) | Stone |

Blocks crack as they take damage. Stone is the toughest, then wood, then ice.

## Getting started

You need **Python 3.9+** installed.

```bash
# 1. Clone the repo
git clone https://github.com/<your-username>/Angry-Birds-Game.git
cd Angry-Birds-Game

# 2. (Recommended) create a virtual environment
python -m venv venv

# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 3. Install the only dependency
pip install -r requirements.txt

# 4. Run the game
python main.py
```

> **Note:** run `python main.py` from inside the project folder. The game loads images, fonts and sound using relative paths, so it won't find them if you launch it from somewhere else.

## Project structure

```
Angry-Birds-Game/
├── main.py              # Entry point: starts Pygame, music, and the game loop
├── game.py              # Game class: window, clock, and switching between screens
├── assets/
│   ├── images/          # Birds, blocks (with cracked versions), slingshot, backgrounds
│   ├── fonts/           # Custom font used in all menus and in-game text
│   └── sound/           # Background music
├── sprites/
│   ├── bird.py          # Bird types, launch physics, and damage values
│   ├── block.py         # Wood/ice/stone blocks, health, and damage sprites
│   └── catapult.py      # Slingshot: dragging, power, and angle calculation
├── states/
│   ├── menu_state.py    # Main menu with name inputs and rules
│   ├── game_state.py    # The match itself: turns, collisions, win check
│   └── gameover_state.py# Winner screen with play again / menu / quit
└── utils/
    └── constants.py     # Screen size, gravity, block health, bird damage tables
```

## Tweaking the game

Most of the game's feel lives in `utils/constants.py`. You can change gravity, launch power, block health, and how much damage each bird does to each material without touching any other file.

## Built with

- Python
- [Pygame](https://www.pygame.org/) 2.6.1
