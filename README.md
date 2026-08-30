Social Distance Infection Survival Game

🎮 **Social Distance Game**

A Python Pygame-based infection survival simulation where players avoid infected moving agents while trying to survive until all infected agents recover.

## 📌 Overview

Social Distance Infection Survival Game is an interactive 2D game built using Python and Pygame.

The game simulates infection spread among moving agents. Players must avoid infected agents while the infection spreads and recovers over time. The project demonstrates basic game development concepts such as collision detection, movement, infection simulation, win/lose conditions, scoring, and multiplayer controls.

## 🚀 Features

- 🎮 Single-player infection avoidance game
- 👥 Two-player survival mode
- 🦠 Infection spread between agents
- 💚 Healthy and infected agent states
- ⏱️ Recovery after a fixed time
- 🧱 Wall-bouncing agent movement
- 🕹️ Keyboard-based player controls
- 🏆 Win condition when all agents recover
- ❌ Lose condition when a player touches an infected agent
- 📊 Score and high-score tracking in single-player mode
- 🔁 Restart and quit options after game over

## 🏗️ Game Architecture

```text
Player Input
    ↓
Pygame Event Loop
    ↓
Player Movement
    ↓
Agent Movement
    ↓
Infection Spread Logic
    ↓
Collision Detection
    ↓
Win / Lose Decision
    ↓
Screen Rendering
🧠 Game Logic
The game contains multiple moving agents. Some agents are healthy, and one agent starts as infected.
Agents move automatically around the screen and bounce when they hit the window boundaries.
If an infected agent comes close to a healthy agent, the healthy agent becomes infected.
Infected agents recover after a fixed recovery time.
The player must avoid infected agents. If the player touches an infected agent, the game ends.
The player wins if all infected agents recover before the player gets infected.
🎮 Game Modes
Single-Player Mode
File:
social_distance_game.py
In this mode:
- One player starts at the center of the screen
- 20 agents move around the screen
- One random agent starts infected
- Infection spreads between nearby agents
- Infected agents recover after 5 seconds
- Player earns score based on survival time
- Game shows final score and high score
- Player can restart or quit after game over
Controls:
Arrow Keys - Move player
R          - Restart after game over
Q          - Quit after game over
Two-Player Mode
File:
2agents.py
In this mode:
- Two players survive together
- 15 agents move around the screen
- One random agent starts infected
- Infection spreads among agents
- Both players must avoid infected agents
- If either player gets infected, the game is lost
- If all agents recover and both players survive, the game is won
Player 1 controls:
Arrow Keys - Move Player 1
Player 2 controls:
W - Move up
A - Move left
S - Move down
D - Move right
⚙️ Tech Stack
- Programming Language: Python
- Game Library: Pygame
- Concepts Used:
  - Object-Oriented Programming
  - Collision Detection
  - Random Agent Movement
  - Distance Calculation
  - Game Loop
  - Keyboard Input Handling
  - State-Based Game Logic
📁 Project Structure
social_distance/
│── social_distance_game.py
│── 2agents.py
│── tempCodeRunnerFile.py
│── README.md
⚡ Setup Instructions
1️⃣ Clone Repository
git clone https://github.com/your-username/social-distance-game.git
cd social-distance-game
2️⃣ Install Pygame
pip install pygame
3️⃣ Run Single-Player Mode
python social_distance_game.py
4️⃣ Run Two-Player Mode
python 2agents.py
📊 Output
The game displays a Pygame window where:
- Green circles represent healthy agents
- Red circles represent infected agents
- Blue circle represents the player in single-player mode
- Blue and orange circles represent two players in multiplayer mode
The player must avoid infected agents until the infection disappears.
📈 Learning Outcomes
This project helped demonstrate:
- How to build a game loop using Pygame
- How to handle keyboard input
- How to simulate autonomous moving agents
- How to calculate distance-based collisions
- How infection-like behavior can spread in a simulation
- How to implement win and lose conditions
- How to use classes for game objects
- How to build both single-player and two-player modes
🔮 Future Improvements
- Add start menu and difficulty levels
- Add timer-based levels
- Add sound effects
- Add background music
- Add pause/resume option
- Add better graphics and animations
- Add health/lives system
- Add obstacles on the map
- Add persistent high-score storage
- Add AI-based agent movement
- Add web version using JavaScript or Pygame Web
👩‍💻 Author
Srimanvi Konda
📜 License
This project is developed for learning, simulation, and portfolio demonstration.
⭐ Summary
Social Distance Infection Survival Game demonstrates how Python and Pygame can be used to build an interactive simulation-based survival game.
The project combines:
- Player movement
- Random agent movement
- Infection spread simulation
- Recovery timing
- Collision detection
- Win/loss game states
- Single-player and two-player gameplay
