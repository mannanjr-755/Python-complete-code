# Python Complete Code

A collection of Python scripts covering everything from beginner fundamentals to advanced concepts and small real-world projects. This repository serves as a learning resource and a set of reusable examples for Python programming.

## Table of Contents

- [Project Overview](#project-overview)
- [What's Inside](#whats-inside)
- [Key Features](#key-features)
- [Technologies Used](#technologies-used)
- [Getting Started](#getting-started)
- [Usage](#usage)
- [Configuration](#configuration)
- [Project Structure](#project-structure)

## Project Overview

This repo is a personal Python learning journey. It contains:

- **Chapter-based lessons** (`chapter1.py` through `chapter13.py`) that build up Python knowledge step by step.
- **Topic-focused scripts** covering each core concept in isolation (variables, operators, strings, lists, tuples, sets, dictionaries, conditionals, loops, functions, OOP, and file handling).
- **Advanced Python examples** showing modern features and functional programming tools.
- **Small projects** such as a number-guessing game and a typing-speed test.
- **Two AI-powered apps**: a voice assistant named **Jarvis** and a WhatsApp auto-reply bot.

## What's Inside

### Learning Scripts

| File(s) | Topic |
| --- | --- |
| `variable.py`, `operator.py` | Variables, data types, and operators |
| `string.py`, `list.py`, `tuple.py`, `sets.py`, `dictionry.py` | Built-in data structures |
| `conditional.py`, `loap.py` | Conditionals and loops |
| `function.py`, `inheritance.py`, `object oriented.py` | Functions and OOP |
| `file.py` | File handling |
| `jokes.py` | Fun string/print practice |
| `chapter1.py` - `chapter13.py` | Progressive chapter lessons (print, modules, `os`, `pyttsx3`, and more) |
| `Advancedpy1.py`, `Advanced2.py` | Walrus operator, `match`/`case`, type hints, exception handling, `enumerate`, list comprehensions, `lambda`, `map`, `filter`, `reduce`, `join`, `format` |

### Projects

- `project1.py` / `project2.py` - Number-guessing game (random + loops).
- `code.py` - Typing-speed test that measures how fast you type a random word.
- `code.txt` / `tables/` - Generated output files (multiplication tables and sample text).

### AI Apps

- **`Jarvis/`** - A voice-controlled virtual assistant:
  - Listens via microphone (`speech_recognition`)
  - Responds using text-to-speech (`pyttsx3` / `gTTS` + `pygame`)
  - Answers questions using the OpenAI API
  - Opens websites and plays songs from `musicLibrary.py`
  - Fetches news via the News API
- **`Ai auto replay/`** - A WhatsApp-style auto-reply bot:
  - `01_get_cursor.py` - helper to find screen coordinates with `pyautogui`
  - `02_openai.py` - generates reply text with the OpenAI API
  - `03_bot.py` - selects, copies, and auto-replies to the latest chat message

## Key Features

- Covers Python from zero to advanced topics in one place.
- Each concept is isolated in its own runnable script for easy study.
- Includes working AI projects (voice assistant + auto-reply bot).
- Requires only an OpenAI API key (and News API key) for the AI features.
- Virtual environments (`env`, `env1`, `env2`, `Jarvis/.venv`) are included so the projects can run immediately.

## Technologies Used

- **Python 3.14**
- **OpenAI API** (`openai` package) - chat completions
- **Speech recognition** (`speech_recognition`, `pocketsphinx`)
- **Text-to-speech** (`pyttsx3`, `gTTS`)
- **Audio playback** (`pygame`)
- **UI automation** (`pyautogui`, `pyperclip`)
- **Networking** (`requests`)
- **Data libraries** (`numpy`, `pandas`) - listed in `requirment.txt`

## Getting Started

### Prerequisites

- Python 3.10+ installed on your machine.
- An OpenAI API key for the Jarvis assistant and auto-reply bot (optional for the rest).

### Setup

The repo already includes ready-to-use virtual environments:

```bash
# Option A: use the included environments
Jarvis\.venv\Scripts\activate        # for Jarvis
env\Scripts\activate                 # for general scripts

# Option B: create your own environment
python -m venv .venv
.venv\Scripts\activate
pip install -r requirment.txt
```

Note: `requirment.txt` is encoded as UTF-16. It lists packages such as `numpy`, `pandas`, `openai`, `speechrecognition`, `pyttsx3`, `gTTS`, `pygame`, `pyautogui`, `pyperclip`, and `requests`.

### Configuration

Before running the AI projects, replace the API-key placeholders in the code:

- `Jarvis/main.py` - set your OpenAI key and News API key
- `Jarvis/client.py` - set your OpenAI key
- `Ai auto replay/02_openai.py` and `03_bot.py` - set your OpenAI key

## Usage

Run any script directly:

```bash
python chapter1.py
python list.py
python code.py
python project2.py
```

Run the Jarvis voice assistant:

```bash
cd Jarvis
python main.py
```

Run the auto-reply bot (tune the mouse coordinates with `01_get_cursor.py` first):

```bash
cd "Ai auto replay"
python 03_bot.py
```

## Project Structure

```
Python complete code/
|-- chapter1.py ... chapter13.py   # chapter lessons
|-- variable.py ... Advanced2.py   # topic scripts & advanced examples
|-- code.py, project1.py, project2.py  # small projects
|-- requirment.txt                 # Python dependencies
|-- tables/                        # generated multiplication tables
|-- Jarvis/                        # AI voice assistant (main.py)
|   |-- client.py                  # OpenAI test client
|   |-- musicLibrary.py            # song dictionary
|   `-- .venv/                     # virtual environment
|-- Ai auto replay/                # WhatsApp auto-reply bot
|   |-- 01_get_cursor.py
|   |-- 02_openai.py
|   `-- 03_bot.py
`-- env, env1, env2/               # virtual environments
```

## License

This project is for educational purposes. Use it freely for learning and experimentation.