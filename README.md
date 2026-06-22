# DecodeLabs — Rule-Based AI Chatbot (Project 1)

A small, educational rule-based chatbot built with Python and tkinter. This project demonstrates a simple Input→Process→Output (IPO) pipeline using a Python dictionary as the chatbot "knowledge base" for instant, traceable replies.

## Features
- Lightweight GUI using Python's built-in `tkinter` (no external GUI libs)
- Rule-based replies stored in a Python `dict` for O(1) lookups
- Sanitization of user input (case/whitespace tolerant)
- Traceable responses and a small set of quick-command buttons
- Exit/kill commands to gracefully terminate the chat loop

## Requirements
- Python 3.8 or newer (Windows, macOS, Linux)
- `tkinter` (included with standard Python installers on most platforms)

## Running the app
1. Open a terminal and change into the `Chat_bot` directory.

```bash
cd Chat_bot
python chatbot.py
```

On Windows you may need to run `python` as the version you have installed (for example `python3` or the full path to the interpreter).

## Usage
- Type messages into the input field and press Enter or click Send.
- Quick buttons provide common inputs like "hello", "help", "ai", "python", "joke", and "bye".
- To exit the chatbot gracefully, type `exit`, `quit`, `bye`, or `goodbye`.
- Type `help` to see supported commands listed by the bot.

## Project structure
- `chatbot.py` — Main application source (GUI and rule-based logic)

## Notes
- This is an educational project intended for learning fundamentals of chatbots and GUI programming. It is not an ML-based chatbot; replies come from pre-defined rules.

## License
Use as you like for learning and teaching. No warranty.
