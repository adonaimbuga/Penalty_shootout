# Penalty Kingz ⚽

A small browser-playable penalty shootout game built with **Python** and **Pygame**. I created it as a hands-on project to apply the Python fundamentals I learned in my first university programming course, while learning how to package and publish a game for the web.

## Play

**[Play Penalty Kingz](https://adonaimbuga.github.io/Penalty_shootout/)**

## How to play

- Take **5 penalty shots**.
- Press **A** to shoot left.
- Press **S** to shoot centre.
- Press **D** to shoot right.
- The goalkeeper randomly chooses a direction for each shot.
- Score as many goals as possible.
- Press **R** to restart after the match.

## Features

- Five-shot match with a live score.
- Random goalkeeper direction selection.
- Ball movement calculated toward the selected target.
- Custom pitch, goal, goalkeeper, and scoreboard drawn with Pygame.
- Browser deployment powered by Pygbag and GitHub Pages.

## Built with

- Python
- Pygame
- Pygbag
- GitHub Actions
- GitHub Pages

## Run locally

1. Clone the repository:
   ```bash
   git clone https://github.com/adonaimbuga/Penalty_shootout.git
   cd Penalty_shootout/PenaltyKingz
   ```

2. Install the Python game dependency:
   ```bash
   python -m pip install pygame
   ```

3. Run the game:
   ```bash
   python main.py
   ```

To build the browser version locally, install Pygbag and run:
```bash
python -m pip install pygbag==0.9.3
python -m pygbag --build --title "Penalty Kingz" .
```

## Project structure

```text
PenaltyKingz/
├── main.py        # Game loop, input, scoring, and match flow
├── settings.py    # Screen settings and colour palette
├── pitch.py       # Pitch and goal drawing
├── ball.py        # Ball movement and reset logic
└── goalkeeper.py  # Goalkeeper drawing and random direction
```

## Analytics

The published page is configured for optional GoatCounter page-view analytics. Analytics track visits to the game page; they do not currently track individual shots, goals, or completed matches.

## Author

**Adonai Mbuga**  
[GitHub](https://github.com/adonaimbuga) · [LinkedIn](https://www.linkedin.com/)
