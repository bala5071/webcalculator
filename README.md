# WebCalculator

A small, secure, maintainable web-based calculator built with Python and Flask. It accepts two numeric inputs (integers or decimals) and an operator (addition, subtraction, multiplication, division), performs the requested arithmetic on the server using Python's Decimal arithmetic for deterministic precision, and returns the result via a web UI or a JSON API.

Key features

- 🧮 High-precision arithmetic using Decimal
- 🌐 Simple web UI (HTML form) for interactive use
- 🔁 Stateless REST JSON API for programmatic use
- ✅ Robust server-side validation with clear error messages
- 🧪 Unit and integration tests using pytest
- ⚙️ Configurable via environment variables (.env)

Technology stack

- Python 3.11.4 (target)
- Flask==2.2.5
- python-dotenv==1.0.0
- pytest==7.3.2
- requests==2.31.0 (used in tests)
- black==24.3.0 (dev)
- flake8==6.0.0 (dev)
- gunicorn==20.1.0 (optional for production)

Requirements

- Windows (tested), but code is cross-platform
- Python 3.11.4
- pip (to install dependencies)

Project layout

C:\Users\balas\Documents\Projects\webcalculator

- README.md - this file
- requirements.txt - pinned dependencies
- .env.example - example environment variables
- .gitignore - recommended git ignores
- run.bat - helper to run app on Windows
- logs/ - application logs (created at runtime)
- webcalculator/ - Python package with application code
  - __init__.py
  - app.py
  - config.py
  - calculator.py
  - exceptions.py
  - utils.py
  - templates/ - Jinja2 templates
  - static/css/style.css - basic styling
- tests/ - pytest test suite

Quick start (Windows)

1. Open PowerShell and change directory:

```powershell
cd "C:\Users\balas\Documents\Projects\webcalculator"
```

2. Create virtual environment and activate:

```powershell
python -m venv venv
venv\Scripts\activate
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Create a .env file from the example and edit as needed (SECRET_KEY optional for local development):

```powershell
copy .env.example .env
# then edit .env with a text editor
```

5. Run the app (development):

```powershell
set FLASK_APP=webcalculator.app:create_app
set FLASK_ENV=development
python -m flask run
```

Or use the helper:

```powershell
.\run.bat
```

Visit the UI at http://127.0.0.1:5000/ or call the API at POST http://127.0.0.1:5000/api/calculate

Configuration

The application reads configuration from environment variables. See `.env.example` for defaults. Important variables:

- SECRET_KEY (optional for development) - if not set, Flask sessions will not be cryptographically signed (do NOT use without SECRET_KEY in production)
- FLASK_ENV (development or production)
- LOG_LEVEL (DEBUG, INFO, WARNING, ERROR)
- LOG_FILE (path to the file to write logs)
- DECIMAL_PRECISION (integer between 1 and 50) - decimal arithmetic precision

API examples

Web UI

- Use the web form to enter `a`, `b`, and select an operator. Press Calculate and the result page will display the calculation.

JSON API (programmatic)

Request (JSON):

POST /api/calculate
Content-Type: application/json

```json
{ "a": "1.25", "b": "0.25", "operator": "+" }
```

Success response (200):

```json
{
  "status": "success",
  "a": "1.25",
  "b": "0.25",
  "operator": "+",
  "result": "1.50"
}
```

Validation error (400):

```json
{ "status": "error", "message": "Operand 'a' is not a valid decimal" }
```

Calculation error (400), e.g. division by zero:

```json
{ "status": "error", "message": "Division by zero" }
```

Testing

Run the test suite with pytest:

```powershell
venv\Scripts\activate
pytest -q
```

This runs unit and integration tests. Tests use Flask test client and do not require a running server.

Development

- Format code with Black:

```powershell
venv\Scripts\activate
python -m black .
```

- Lint with flake8:

```powershell
venv\Scripts\activate
flake8
```

Security notes

- SECRET_KEY must be set for production. The app will run without it for convenience in development, but sessions will not be signed.
- All input validation is performed server-side. Do not rely on client-side validation.

Contributing

Contributions are welcome. Please follow these guidelines:

- Write tests for new features
- Keep functions short and focused
- Follow PEP8 and format with Black

License

MIT License

Acknowledgements

Built as an educational example and minimal web service implementation.
