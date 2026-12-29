# Flask Calculator

A responsive dark-mode calculator built with Flask, Python, HTML, CSS, and JavaScript. The frontend sends expressions to a Flask API, where Python's `ast` module safely validates and evaluates supported arithmetic without using `eval()`.

## Project structure

```text
api/index.py          Flask app and safe calculation API
templates/index.html  Calculator interface
static/style.css      Responsive dark-mode styling
requirements.txt      Python dependencies
vercel.json           Vercel Python build and routing
```

## Run locally

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Start the app:
   ```bash
   python api/index.py
   ```
4. Open `http://127.0.0.1:5000`.

## Push to GitHub

1. Initialize Git if needed:
   ```bash
   git init
   ```
2. Add and commit:
   ```bash
   git add .
   git commit -m "Add Flask calculator"
   ```
3. Create a repository on GitHub, then connect it:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
   git branch -M main
   git push -u origin main
   ```

## Deploy on Vercel

1. Go to [vercel.com](https://vercel.com) and choose **Add New → Project**.
2. Import the GitHub repository.
3. Keep the default framework preset or select **Other**.
4. Leave build/output settings at their defaults; `vercel.json` configures the Python build and route.
5. Click **Deploy**.
6. Open the generated `*.vercel.app` URL.
