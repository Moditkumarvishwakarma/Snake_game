🐍 Snake and Apple Game (Pygame)

A simple and fun Snake Game built using Python and Pygame with sound effects, increasing difficulty, and score tracking.

🎮 Features
Classic Snake gameplay
Apple eating with sound effects 🍎
Score display
Increasing game speed as score increases
Collision detection:
Self collision
Boundary collision
Background music 🎵
Game Over screen with restart option
🛠️ Technologies Used
Python
Pygame
📂 Project Structure
.
├── main.py
├── apple.jpg
├── block.jpg
├── back.jpg
├── background.mp3
├── eat.wav
├── over.wav
├── README.md
└── .gitignore
▶️ How to Run
1. Install dependencies
pip install pygame
2. Run the game
python main.py
🎯 Controls
Key	Action
↑ Arrow	Move Up
↓ Arrow	Move Down
← Arrow	Move Left
→ Arrow	Move Right
Enter	Restart Game
Escape	Exit Game
📸 Gameplay Logic
Snake moves continuously
Eating apple increases length
Every 5 points → speed increases
Game ends if:
Snake hits itself
Snake hits boundary
🔊 Assets Required

Make sure these files are in the same folder:

apple.jpg
block.jpg
back.jpg
background.mp3
eat.wav
over.wav
💡 Future Improvements
Add pause button
Add high score saving
Add levels
Better UI/graphics
👨‍💻 Author

Created by Modit Vishwakarma