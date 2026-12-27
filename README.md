# Shape Reflex Game

![Gameplay Demo](demo.gif)

A fast-paced arcade reflex game built from scratch in **Python** using **Pygame** and **Object-Oriented Programming (OOP)**.

## How to Play
* **Objective:** Identify the target shape displayed at the top of the screen (`Target: ...`) and catch it before it reaches the bottom.
* **Controls:** **Left Click** on the target shape, or hover your cursor over it and press **SPACE** (optimized for both mouse and Mac trackpad).
* **Scoring & Lives:**
  * Catching the correct target shape: **+1 point**
  * Clicking the wrong shape: **-1 point**
  * Letting a target shape fall off-screen: **-1 life** (you start with 3 lives)

## Technical Highlights
* **Object-Oriented Architecture:** Uses inheritance with a base `Shape(pygame.sprite.Sprite)` parent class shared across four distinct geometric subclasses (`Rectangle`, `Circle`, `Triangle`, `Hexagon`) to keep the code clean and modular.
* **Event-Driven Game Loop:** Uses custom timers to spawn shapes at regular intervals, handles mouse and keyboard controls, and updates all on-screen sprites smoothly.
* **Ergonomic UX:** Supports dual input methods (mouse click or hover + Spacebar) for comfortable gameplay across different devices.
## How to Run
1. Install Pygame: `pip install -r requirements.txt`
2. Launch the game: `python game.py`
