# svdhjasvjha Demo

A minimal Flask application that demonstrates the provided `process_svdhjasvjha` function, which simply reverses the string **"svdhjasvjha"**.

## Files

- **index.html** – A tiny frontend that loads on page start, calls the backend API, and displays the reversed string.
- **app.py** – Flask backend containing the original code snippet, an endpoint serving the HTML file, and an API endpoint (`/api/reverse`) that returns the reversed string as JSON.
- **requirements.txt** – Lists the required Python package (`Flask`).
- **README.md** – This documentation.

## How it works

1. When you run `app.py`, Flask serves `index.html` at the root URL (`/`).
2. The browser script fetches `/api/reverse`.
3. The `/api/reverse` route calls `process_svdhjasvjha()`, which reverses the hard‑coded string and returns it.
4. The frontend displays the result.

## Running the project

```bash
# Install dependencies
pip install -r requirements.txt

# Start the server
python app.py
```

Visit `http://127.0.0.1:5000/` in your browser to see the demo.

## Extra description

The term **svdhjasvjha** is the literal string used in the example function. The application showcases how to integrate a simple Python operation into a web service with Flask.
