# Python Calculator (beginner-friendly)

A simple calculator you open in your web browser. Python runs the math on your computer; HTML/CSS/JavaScript draw the buttons.

## Project layout

```
python-calculator/
├── app.py              # Python web server + math logic
├── requirements.txt    # Python packages to install (Flask)
├── templates/
│   └── index.html      # Calculator page (what you see)
└── static/
    ├── style.css       # Colors, layout, buttons
    └── calculator.js   # Button clicks update the input box
```

## How it works (big picture)

1. You run `python app.py` — Python starts a small web server on port 5000.
2. You open `http://127.0.0.1:5000` in Chrome/Edge/Firefox.
3. Flask sends `index.html` to your browser.
4. You type or click numbers and operators, then press **=**.
5. The browser **POST**s the expression to `/calculate`.
6. `app.py` checks the input is safe, runs the math, and sends the page back with the answer.

## Setup (first time)

Open a terminal in this folder, then:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Then open: **http://127.0.0.1:5000**

To stop the server: press `Ctrl+C` in the terminal.

## Try these examples

- `2 + 2` → 4
- `10 / 4` → 2.5
- `(3 + 5) * 2` → 16

## Learn more

- Edit `templates/index.html` to change the page structure.
- Edit `static/style.css` to change colors and size.
- Edit `app.py` to change how math is validated or computed.
