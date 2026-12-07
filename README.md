# Quick-Note Application

A lightweight single-page note-taking web application built with **Python (Flask)**, **SQLite**, and **HTML/CSS/JavaScript**. Notes are saved persistently in a local SQLite database and rendered dynamically on the same page without browser reloads.

## Features
- **Single-Page Interface:** Add and view notes seamlessly using the Fetch API without page refreshes.
- **Persistent Storage:** Automatically initializes a local SQLite (`notes.db`) database so notes remain saved across sessions.
- **Timestamps:** Records and displays the creation date and time for each saved note.

## Tech Stack
- **Backend:** Python, Flask
- **Database:** SQLite3
- **Frontend:** HTML5, CSS3, Vanilla JavaScript

## How to Run Locally

1. **Clone the repository:**
   ```bash
   git clone https://github.com/chatradivya8-wq/quick-note-app.git
   cd quick-note-app
   ```

2.Create and activate a virtual environment:

Bash
python -m venv venv
venv\Scripts\activate

3.Install Flask and run the app:

Bash
pip install flask
python app.py

Open in browser:
Visit [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser.
