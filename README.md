# Hangman Game in Python

![Hangman](https://upload.wikimedia.org/wikipedia/commons/thumb/8/8d/Hangman_game.png/320px-Hangman_game.png)

**Project Name:** Hangman Game  
**Language:** Python  
**Internship:** Python Programming Internship at CodeAlpha  
**Author:** Arya Madiwale  

---

## 🧩 Table of Contents
1. [Project Overview](#project-overview)  
2. [Objective](#objective)  
3. [Features](#features)  
4. [How to Play](#how-to-play)  
5. [Project Structure](#project-structure)  
6. [Future Enhancements](#future-enhancements)  
7. [Acknowledgements](#acknowledgements)

---

## 📘 Project Overview
This project is a simple **Hangman game** implemented in Python as part of the **Python Programming Internship at CodeAlpha**.  
The game selects a random word from a predefined word list and challenges the player to guess it letter by letter.  
The player has a limited number of lives, and wrong guesses reduce their remaining lives.

---

## 🎯 Objective
- Learn and apply Python programming concepts such as **loops, conditionals, lists, functions, and string manipulation**.  
- Implement a **text-based interactive game** with **real-time updates** and **ASCII art graphics**.  
- Understand **game logic and flow control** using Python.

---

## ⚙️ Features
- Random word selection from a predefined list.  
- Dynamic display of guessed and unguessed letters.  
- ASCII-based visualization for hangman stages.  
- Life tracking and player feedback.  
- Win/Lose detection with end-game messages.  
- Beginner-friendly and simple to run.

---

## 🕹️ How to Play
- Run the game in your terminal using:
  python hangman.py
- The game will display underscores (_) representing each letter of a hidden word.
- Type a letter and press Enter to make a guess.
- If your guess is correct, it will reveal in the word.
- If your guess is wrong, you lose one life — and the hangman figure updates.
- You have 6 lives in total.
- The game ends when:
  You guess all letters correctly → 🎉 YOU WIN!
  You lose all lives → 💀 YOU LOSE!

---

## 📁 Project Structure
hangman-python/
│
├── hangman.py         # Main game script
├── hangman_words.py   # Contains list of words
├── stages.py          # ASCII art (logo + hangman stages)
└── README.md          # Project documentation

---

## 🚀 Future Enhancements
- Add difficulty levels (easy / medium / hard).
- Add hint system to assist players.
- Expand the word database or integrate an API for random words.
- Create a GUI version using tkinter or pygame.
- Add score tracking and leaderboard features.
- Enable multiplayer or timed mode.

---

## 🙏 Acknowledgements
- Developed as part of the Python Programming Internship at CodeAlpha.
- Inspired by the classic Hangman game.
- ASCII art adapted from open-source examples.

---

⭐ Thank you for exploring this project! Feel free to fork, improve, and share your own version.
