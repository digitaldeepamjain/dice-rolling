# 🎲 Dice Rolling Game (Python) — Full Beginner Guide

This is a simple **Dice Rolling Game** made using Python.  
Even if you’ve never written a single line of code, don’t worry — this guide will help you run it easily.

---

## 🪄 1. What This Program Does

This small game lets you roll a dice on your computer.  
When you press **Enter**, the game shows a random number between **1 and 6**, just like a real dice.  
If you type **q**, the game stops.

---

## 🧰 2. What You Need Before Running It

You only need one thing — **Python** installed on your computer.

### 💻 Step 1: Check if Python is Installed

1. Open **Command Prompt (Windows)** or **Terminal (Mac/Linux)**.  
2. Type the following and press **Enter**:
   ```bash
   python --version
   ```
3. If you see something like `Python 3.10.0` or `Python 3.12.1`, you’re good to go!  
   If it says `'python' is not recognized`, then install Python first.

### 🐍 Step 2: Install Python (if not installed)

1. Go to [https://www.python.org/downloads/](https://www.python.org/downloads/)
2. Click on **Download Python (latest version)**.
3. Run the installer.
4. During installation, make sure to **check the box** that says:
   > “Add Python to PATH”
5. Finish the installation.

---

## 📂 3. How to Set Up the Program

1. Open **Notepad** or any text editor.
2. Copy this code and paste it inside:

   ```python
   import random

   print("Press Enter for rolling dice & q for quit")

   def roll_dice():
       while True:
           choice = input("Press Enter to roll dice 🎲: ")
           choice = choice.strip()
           if choice == "q":
               break
           elif choice == "":
               numbers = random.randint(1,6)
               print(f"Rolling dice number is {numbers}")
           else:
               print("Input is invalid")
       print("Game Over!!")
       again = input("Press Enter to Play Again : ").strip()
       if again == "":
           roll_dice()

   roll_dice()
   ```

3. Save this file as:
   ```
   dice_game.py
   ```
4. While saving, select **Save as type → All Files** (not .txt).

---

## ▶️ 4. How to Run the Game

1. Go to the folder where you saved the file.
2. Right-click → “Open in Terminal” (or open Command Prompt there).
3. Type this and press Enter:
   ```bash
   python dice_game.py
   ```

Your dice game will start running!

---

## 🎮 5. How to Play

When the game starts, you’ll see:
```
Press Enter for rolling dice & q for quit
Press Enter to roll dice 🎲:
```

- **Press Enter** → Dice rolls and gives a random number (1 to 6).  
- **Type q** → Game stops.  
- **After Game Over**, press Enter again to play again.

---

## 📘 6. Example Gameplay

```
Press Enter for rolling dice & q for quit
Press Enter to roll dice 🎲:
Rolling dice number is 4
Press Enter to roll dice 🎲:
Rolling dice number is 1
Press Enter to roll dice 🎲:
q
Game Over!!
Press Enter to Play Again :
```

---

## 💡 7. How It Works (Simple Explanation)

| Code Part | Simple Explanation |
|------------|--------------------|
| `import random` | Loads Python’s random number tool. |
| `input()` | Lets you type something in the terminal. |
| `random.randint(1,6)` | Generates a random number between 1 and 6. |
| `while True:` | Keeps the game running in a loop. |
| `if choice == "q":` | Stops the game if you type q. |
| `elif choice == "":` | Rolls the dice if you just press Enter. |
| `else:` | Shows error if you type anything else. |

---

## 🏁 8. Summary

✅ Press **Enter** → Dice rolls  
✅ Type **q** → Game ends  
✅ Press **Enter** after Game Over → Play again

---

### ℹ️ About This Project 👨‍🎓 

**Name:** Deepam Jain  
&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; [![Email](https://cdn-icons-png.flaticon.com/24/732/732200.png)](mailto:digitaldeepamjain@gmail.com) &nbsp; [![LinkedIn](https://cdn-icons-png.flaticon.com/24/174/174857.png)](https://www.linkedin.com/in/digitaldeepam/)  &nbsp; [![GitHub](https://cdn-icons-png.flaticon.com/24/733/733553.png)](https://github.com/digitaldeepamjain)

---

## 🚀 Learn Python with Tutedude [![Tutedude](https://cdn-icons-png.flaticon.com/24/5968/5968350.png)](https://tutedude.com/category/python)

Level up your Python skills with the [Tutedude Python Course](https://tutedude.com/category/python)!  
Use the promo code below and get **₹200 off** instantly.

🎁 **Promo Code:** 
```markdown 
pqrMIxON
``` 
💰 **Reward:** ₹200 off  
🔗 **Course Link:** [https://tutedude.com/category/python](https://tutedude.com/category/python)

[![Tutedude](https://storage.googleapis.com/test694/Images/logo-hm.webp)](https://tutedude.com/category/python)

Happy Learning! 🐍