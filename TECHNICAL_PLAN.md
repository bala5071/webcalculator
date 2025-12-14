## 1. PROJECT OVERVIEW & OBJECTIVES

- Problem Statement:
  Build a small, secure, maintainable, and fully functional web-based calculator that accepts two numeric inputs (integers or decimals) and an operator (addition, subtraction, multiplication, division) from a user via a web interface, performs the requested arithmetic operation on the server (using Python), handles invalid inputs and errors (e.g., division by zero), and returns/display the result. The solution must be deterministic and precise for decimal inputs using Python's Decimal arithmetic to avoid floating-point rounding surprises.

- Target Users:
  - Non-technical end users who need a simple web calculator.
  - Developers or QA who will run and test the application locally.
  - Instructors / students needing a minimal example of a Python web app.

- Core Functionality (3-5 main features):
  1. Web form (HTML) to accept two numeric inputs and an operator (radio buttons or select).
  2. Server-side validation and parsing of user inputs (support integer and decimal strings).
  3. Calculation engine that performs add, subtract, multiply, divide using Decimal (high precision).
  4. Result display page showing operation, operands, and result; meaningful error messages shown if validation fails.
  5. RESTful endpoint that supports JSON POST for programmatic use (POST /api/calculate -> JSON response).

- Success Criteria:
  - The web app runs on Windows under the given project directory C:\Users\balas\Documents\Projects\webcalculator and starts with documented commands.
  - All four operations return correct results for integer and decimal inputs.
  - Decimal operations use Decimal and respect precision; tests for edge cases (division by zero, invalid input) pass.
  - Unit tests and integration tests run with pytest and all tests pass.
  - The README provides step-by-step setup and usage instructions.
  - Error messages are user-friendly and logged.

- Scope:
  - IN SCOPE:
    - Local web app (no remote hosting required).
    - Server-side calculation using Python (Flask).
    - HTML pages with form, result page, CSS styling.
    - JSON API endpoint for programmatic calculation.
    - Unit and integration tests using pytest.
    - Configuration via .env variables.
  - OUT OF SCOPE:
    - User authentication.
    - Persistence/storage (no database).
    - Advanced math functions (exponent, root, trigonometry).
    - High-availability deployment or container orchestration.
    - Client-side heavy validation (we will provide minimal JS, but server-side is authoritative).

---

## 2. TECHNOLOGY STACK (Specific Versions Required)

- Programming Language:
  - Python 3.11.4
  - Why: Modern language features, type hints, stable on Windows, widely supported.

- Core Framework:
  - Flask==2.2.5
  - Why: Lightweight, easy to implement a small web interactive app, simple routing, templating with Jinja2.

- Key Libraries (name==version and purpose):
  - python-dotenv==1.0.0  # Load environment variables from .env file
  - pytest==7.3.2  # Testing framework for unit and integration tests
  - requests==2.31.0  # Used in tests for JSON API integration tests (if needed)
  - gunicorn==20.1.0  # Optional for production WSGI server (not required on Windows, for documentation only)
  - coverage==7.2.0  # Optional code coverage measurement for tests
  - black==24.3.0  # Code formatter (developer convenience)
  - flake8==6.0.0  # Linter (developer convenience)
  - Werkzeug and Jinja2 are dependencies of Flask and need not be listed separately but will be installed with Flask.

- Database/Storage:
  - None required. No persistent storage. All operations are in-memory and stateless.

- External Services/APIs:
  - None.

- Development Tools:
  - pytest==7.3.2 (tests)
  - black==24.3.0 (formatter)
  - flake8==6.0.0 (linter)
  - python-dotenv==1.0.0 (env loading)
  - Editor: any (VSCode recommended)

Justification summary: The stack is intentionally minimal (Flask + builtins) to keep it simple, maintainable, and easy to run locally as requested.

---

## 3. COMPLETE FILE & DIRECTORY STRUCTURE

Project root path (absolute): C:\Users\balas\Documents\Projects\webcalculator

Exact directory tree with descriptions and whether file is manually created:

```
C:\Users\balas\Documents\Projects\webcalculator\
├── README.md                      # Manual - Project documentation and usage
├── requirements.txt               # Manual - pinned dependencies
├── .env.example                   # Manual - env variables template
├── .gitignore                     # Manual - Git ignore rules
├── run.bat                        # Manual - Windows run helper
├── logs\                          # Manual - runtime logs (created at runtime if needed)
│   └── webcalculator.log          # Auto-created when app runs (if logging to file)
├── webcalculator\                  # Manual - Python package (application code)
│   ├── __init__.py                # Manual - Package initialize (create_app factory)
│   ├── app.py                     # Manual - Flask app factory and HTTP routes
│   ├── calculator.py              # Manual - Core calculation engine (business logic)
│   ├── config.py                  # Manual - Configuration loader
│   ├── exceptions.py              # Manual - Custom exceptions
│   ├── utils.py                   # Manual - utility functions and input parsing
│   ├── templates\                 # Manual - Jinja2 HTML templates
│   │   ├── base.html              # Manual - Base layout template
│   │   ├── index.html             # Manual - Form for inputs
│   │   └── result.html            # Manual - Result display / error display
│   └── static\                    # Manual - static assets
│       └── css\
│           └── style.css          # Manual - light CSS styling
└── tests\                         # Manual - pytest suite (tests separate from package)
    ├── __init__.py                # Manual - package initializer for tests
    ├── test_calculator.py         # Manual - unit tests for calculator.py
    └── test_app.py                # Manual - integration tests for Flask endpoints
```

- Why each directory/file exists:
  - README.md: full developer and user instructions, usage examples.
  - requirements.txt: exact versions for pip install.
  - .env.example: shows required environment variables (SECRET_KEY, FLASK_ENV, LOG_LEVEL).
  - .gitignore: prevents committed venv, logs, .env.
  - run.bat: Windows convenience script to activate venv and run server.
  - logs/: directory for application logs. The log file is auto-created at application runtime.
  - webcalculator/: main Python package containing all app code.
    - __init__.py: creates the Flask application factory create_app().
    - app.py: defines routes, API endpoints and integrates the calculator engine.
    - calculator.py: contains calculation functions and public API to compute.
    - config.py: loads environment variables into a Config dataclass.
    - exceptions.py: custom exceptions (ValidationError, CalculationError).
    - utils.py: helpers, input parsers, validators.
    - templates/: HTML templates.
    - static/: CSS and any other static assets.
  - tests/: pytest tests to verify calculator logic and web endpoints.

- Auto-generated vs manually created:
  - Manually created: all files listed except logs/webcalculator.log (auto-created when logging).
  - Virtual environment files (venv/...), __pycache__ folders, and other runtime files are auto-generated.

---

## 4. DATA MODELS & SCHEMAS (If Applicable)

This project does not use a database. However, we define simple data models for runtime structures using Python dataclasses and types for clarity:

1) CalculationRequest (runtime model)
```python
from dataclasses import dataclass
from decimal import Decimal
from typing import Literal

@dataclass
class CalculationRequest:
    a: Decimal                # First operand. Required.
    b: Decimal                # Second operand. Required.
    operator: Literal['+', '-', '*', '/']  # Operator as one of the four symbols
```

Constraints and validation:
- a and b must be Decimal instances (parsed using Decimal).
- operator must be exactly one of the four symbols: '+', '-', '*', '/'.
- No relationships to other models.
- Default values: none (all required).
- Validation rules: If input cannot be parsed to Decimal, ValidationError is raised. If operator not allowed, ValidationError raised. Division by zero raises CalculationError.

2) CalculationResult (runtime model)
```python
from dataclasses import dataclass
from decimal import Decimal

@dataclass
class CalculationResult:
    a: Decimal
    b: Decimal
    operator: str
    result: Decimal
    message: str  # e.g., "OK" or an error message
```

No persistent storage used.

---

## 5. MODULE SPECIFICATIONS (For Each File)

All function signatures include type hints. Files and their responsibilities:

### File: webcalculator/__init__.py
- Module Purpose:
  Initialize package and provide application factory.

- Public functions/classes:
```python
def create_app(config_object: Optional[object] = None) -> "Flask":
    """
    Create and configure the Flask application.

    Args:
        config_object: Optional object providing configuration attributes; if None, default config loaded from config.py

    Returns:
        Configured Flask application instance

    Raises:
        None
    """
```

- Private functions: None.
- Dependencies: imports create_app consumer uses app.create_app to start.
- Error Handling: None.

### File: webcalculator/config.py
- Module Purpose:
  Load configuration from environment (.env) into a Config dataclass.

- Classes:
```python
from dataclasses import dataclass

@dataclass
class Config:
    SECRET_KEY: str
    FLASK_ENV: str  # 'development' or 'production'
    LOG_LEVEL: str  # 'DEBUG', 'INFO', 'WARNING', 'ERROR'
    LOG_FILE: str   # path to log file (optional)
    DECIMAL_PRECISION: int  # default precision for Decimal operations
```

- Public functions:
```python
def load_config() -> Config:
    """
    Read environment variables (via python-dotenv) and return a Config object.
    Raises ValueError if required variables missing.
    """
```

- Dependencies: os, dotenv (from python-dotenv)
- Error Handling: raises ValueError for missing SECRET_KEY, or invalid DECIMAL_PRECISION.

### File: webcalculator/exceptions.py
- Module Purpose:
  Custom exceptions for validation and calculation errors.

- Public classes:
```python
class ValidationError(Exception):
    """Raised when input parsing or validation fails."""

class CalculationError(Exception):
    """Raised for errors during calculation, e.g., division by zero."""
```

- Example usage:
  - raise ValidationError("Operand 'a' is not a valid decimal")

- Dependencies: none.

### File: webcalculator/utils.py
- Module Purpose:
  Utility functions: parse inputs, validate operator and create CalculationRequest.

- Public functions:
```python
from decimal import Decimal
from typing import Tuple
from webcalculator.exceptions import ValidationError

def parse_decimal(value: str) -> Decimal:
    """
    Parse a string into Decimal with normalization.
    Raises:
        ValidationError: if value cannot be parsed or is empty.
    """
```

```python
def validate_operator(op: str) -> str:
    """
    Accepts operator names/characters and returns normalized operator: one of '+', '-', '*', '/'.
    Acceptable inputs: '+', 'add', 'addition', '-', 'sub', '*', 'mul', '/', 'div'
    Raises ValidationError for unsupported operator.
    """
```

```python
def build_request(a_str: str, b_str: str, operator_str: str) -> CalculationRequest:
    """
    Parse strings and return CalculationRequest.
    Raises ValidationError on parsing problems.
    """
```

- Private helpers: internal normalization functions.
- Dependencies: Decimal, exceptions, typing.

- Error Handling: raises ValidationError with descriptive messages.

### File: webcalculator/calculator.py
- Module Purpose:
  Core calculation engine performing arithmetic using Decimal and defined precision.

- Public functions:
```python
from decimal import Decimal
from webcalculator.exceptions import CalculationError
from typing import Literal

def calculate(a: Decimal, b: Decimal, operator: Literal['+', '-', '*', '/']) -> Decimal:
    """
    Perform arithmetic operation.

    Args:
        a: Decimal first operand
        b: Decimal second operand
        operator: one of '+', '-', '*', '/'

    Returns:
        Decimal result

    Raises:
        CalculationError: for division by zero or unsupported operator
    """
```

- Example usage:
```python
>>> from decimal import Decimal
>>> calculate(Decimal('1.5'), Decimal('2'), '+')
Decimal('3.5')
```

- Private Helpers: none needed.

- Dependencies: decimal module (use local context for precision if configured), exceptions.

- Error Handling: raises CalculationError("Division by zero") if operator == '/' and b == 0.

### File: webcalculator/app.py
- Module Purpose:
  Flask application factory, routes for web UI and JSON API.

- Public functions:
```python
from flask import Flask

def create_app(config_object=None) -> Flask:
    """
    Create Flask app, configure it, register routes.

    Returns:
        Flask app.
    """
```

- Flask routes (functions with signatures and behavior):
  - GET /
    - Renders index.html with empty form.
  - POST /calculate
    - Processes form POST (form fields 'a', 'b', 'operator') and returns result.html or index.html with errors.
  - POST /api/calculate (application/json)
    - Request JSON: {"a": "12.3", "b": "4", "operator": "+"}
    - Response JSON success: {"status": "success", "a": "12.3", "b":"4", "operator": "+", "result": "16.3"}
    - Response JSON error: {"status":"error", "message":"Division by zero"}
    - HTTP status codes: 200 for success, 400 for validation errors, 500 for unexpected errors.

- Dependencies: flask, utils, calculator, config, exceptions, logging.

- Error Handling: catches ValidationError -> return 400 with message; CalculationError -> 400 with message; generic Exception -> 500 with generic message and logs details.

- Example:
```python
# In app, use calculation via:
req = build_request(a_str, b_str, operator_str)
result = calculate(req.a, req.b, req.operator)
```

### File: webcalculator/templates/base.html
- Purpose: Base layout with a block content for extending pages.

### File: webcalculator/templates/index.html
- Purpose: Form page for user input; form uses POST to /calculate.
- Required form field names: a, b, operator.

### File: webcalculator/templates/result.html
- Purpose: Shows a summary of the calculation or error messages.

### File: webcalculator/static/css/style.css
- Purpose: Lightweight styling for the form and results.

---

## 6. API DESIGN (If Applicable)

Base URL: http://127.0.0.1:5000/ (default Flask debug server)

1) Web UI endpoints:
- GET /
  - Returns: index.html
  - Status codes: 200 OK
  - Auth: none

- POST /calculate
  - Form-data (application/x-www-form-urlencoded):
    - a: string (required) e.g., "1.23"
    - b: string (required) e.g., "4"
    - operator: string (required) one of "+", "-", "*", "/" or textual synonyms allowed by parser
  - Behavior:
    - Parses inputs server-side, computes, returns result.html on success (200).
    - On validation error, returns index.html with inline error and HTTP 400.
  - Response: HTML page showing result or error.

2) JSON API:
- POST /api/calculate
  - Request (application/json):
    Example:
    {
      "a": "1.25",
      "b": "0.25",
      "operator": "+"
    }
  - Response (success) 200:
    {
      "status": "success",
      "a": "1.25",
      "b": "0.25",
      "operator": "+",
      "result": "1.50"
    }
  - Response (validation error) 400:
    {
      "status": "error",
      "message": "Operand 'a' is not a valid decimal"
    }
  - Response (calculation error) 400:
    {
      "status": "error",
      "message": "Division by zero"
    }
  - Response (server error) 500:
    {
      "status": "error",
      "message": "Internal server error"
    }

- Authentication: none required.

- Notes: All numeric values in JSON are strings to preserve Decimal precision and avoid float conversion issues on the client.

---

## 7. DETAILED IMPLEMENTATION STEPS

Sequential numbered steps; each step includes exact commands or files to create/modify.

Prerequisite: Windows machine with Python 3.11.4 installed and added to PATH.

Step 1: Create project directory (exact path)
- Command (PowerShell or Command Prompt):
  ```powershell
  mkdir "C:\Users\balas\Documents\Projects\webcalculator"
  cd "C:\Users\balas\Documents\Projects\webcalculator"
  ```
- Create the project directories:
  ```powershell
  mkdir webcalculator
  mkdir webcalculator\templates
  mkdir webcalculator\static
  mkdir webcalculator\static\css
  mkdir logs
  mkdir tests
  ```

Step 2: Initialize virtual environment and activate (Windows)
- Command:
  ```powershell
  python -m venv venv
  venv\Scripts\activate
  ```
- Validation checkpoint: prompt should change to (venv) prefix.

Step 3: Create requirements.txt (exact content)
- File: requirements.txt (root)
  ```
  Flask==2.2.5
  python-dotenv==1.0.0
  pytest==7.3.2
  requests==2.31.0
  coverage==7.2.0
  black==24.3.0
  flake8==6.0.0
  ```
- Save file.

Step 4: Install dependencies
- Command:
  ```powershell
  pip install -r requirements.txt
  ```
- Validation checkpoint: pip completes without errors.

Step 5: Create .gitignore and .env.example
- File: .gitignore
  ```
  venv/
  __pycache__/
  *.pyc
  .env
  logs/
  .pytest_cache/
  ```
- File: .env.example
  ```
  SECRET_KEY=change-me-to-a-secret
  FLASK_ENV=development
  LOG_LEVEL=INFO
  LOG_FILE=logs/webcalculator.log
  DECIMAL_PRECISION=28
  ```
- Save both.

Step 6: Create webcalculator/__init__.py
- File: webcalculator\__init__.py
  - Content: Provide create_app import stub and package exports. See module spec.

Step 7: Create webcalculator/config.py
- File: webcalculator\config.py
  - Implement Config dataclass and load_config() reading env variables using python-dotenv and os.environ.
  - Validate SECRET_KEY exists and DECIMAL_PRECISION is an integer >= 1 and <= 50.

Step 8: Create webcalculator/exceptions.py
- File: webcalculator\exceptions.py
  - Add ValidationError and CalculationError classes.

Step 9: Create webcalculator/utils.py
- File: webcalculator\utils.py
  - Implement parse_decimal(value: str) -> Decimal:
    - Strip whitespace; if empty -> raise ValidationError("Input is required")
    - Use Decimal(value) inside try/except; use Decimal(value.replace(',', '')) optionally if comma separators allowed.
    - Normalize (quantize?) not mandatory — just Decimal(value).
  - Implement validate_operator(op: str) -> str:
    - Normalize lower and strip.
    - Map common synonyms:
      - 'add', 'addition' -> '+'
      - 'plus' -> '+'
      - '+' -> '+'
      - 'subtract','sub','minus','-' -> '-'
      - 'multiply','mul','times','*' -> '*'
      - 'divide','div','/' -> '/'
    - If not recognized raise ValidationError("Operator 'xxx' not supported")
  - Implement build_request(a_str, b_str, operator_str) -> CalculationRequest.

Step 10: Create webcalculator/calculator.py
- File: webcalculator\calculator.py
  - Implement calculate(a: Decimal, b: Decimal, operator: str, precision: int = 28) -> Decimal:
    - Use decimal.getcontext().prec = precision within a local context:
      ```python
      from decimal import Decimal, getcontext, localcontext
      with localcontext() as ctx:
          ctx.prec = precision
          if operator == '+':
              return a + b
          ...
      ```
    - For division: check if b == Decimal('0') -> raise CalculationError("Division by zero")
    - Raise CalculationError for unsupported operator (shouldn't happen if validate_operator used).

Step 11: Create webcalculator/app.py
- File: webcalculator\app.py
  - Implement create_app(config_object=None). Behavior:
    - Load config via load_config() if config_object is None.
    - Configure Flask app.secret_key = Config.SECRET_KEY
    - Configure logging:
      - Use logging.basicConfig with level from Config.LOG_LEVEL and FileHandler to Config.LOG_FILE (create logs dir if not exists).
    - Register routes:
      - GET / -> render index.html
      - POST /calculate -> form handling: call build_request(), call calculate() with configured DECIMAL_PRECISION, render result or re-render index with error message and 400 status.
      - POST /api/calculate -> accept JSON, parse fields, call build_request(), calculate, return JSON per API design.
    - Ensure content-type checks for JSON.

Step 12: Create HTML templates
- webcalculator/templates/base.html:
  - Basic HTML5 structure with a block content.
- webcalculator/templates/index.html:
  - Extends base.html; contains form:
    - Input fields:
      - <input name="a" required>
      - <input name="b" required>
      - <select name="operator"> with options +, -, *, /
      - Submit button
  - If rendering with an "error" variable, show it prominently in red.
- webcalculator/templates/result.html:
  - Display the expression "a operator b = result" with proper formatting, and a link back to form.

Step 13: Create CSS
- webcalculator/static/css/style.css
  - Minor styling for input fields, result box, error messages.

Step 14: Create tests/test_calculator.py
- File: tests\test_calculator.py
  - Unit tests:
    - test_addition_integers -> calculate(Decimal('1'), Decimal('2'), '+') == Decimal('3')
    - test_subtraction_decimals -> calculate(Decimal('5.5'), Decimal('2.25'), '-') == Decimal('3.25')
    - test_multiplication -> 2 * 3 = 6
    - test_division -> 7.5 / 2.5 == 3
    - test_division_by_zero_raises -> ensure CalculationError raised
    - test_invalid_operator_raises -> CalculationError
    - test_precision_handling -> e.g., divide numbers that produce repeating decimals and assert precision context is used.

Step 15: Create tests/test_app.py
- File: tests\test_app.py
  - Integration tests using Flask test client:
    - test_get_index_status_code -> GET / returns 200
    - test_post_calculate_success_html -> POST to /calculate form returns 200 and contains result
    - test_api_calculate_success_json -> POST JSON to /api/calculate returns 200 and correct JSON
    - test_api_invalid_input_returns_400 -> invalid numeric string returns 400 and status:error
    - test_api_division_by_zero_returns_400 -> b=0 returns 400 with Division by zero message

Step 16: Create tests/__init__.py
- File: tests\__init__.py
  - Simple content to mark tests as package (can be empty).

Step 17: Create README.md
- File: README.md
  - Include installation steps, environment variables, usage examples (see section 11), testing instructions.

Step 18: Create run.bat (Windows helper)
- File: run.bat
  - Content:
    ```bat
    @echo off
    REM Activate virtualenv and start Flask app
    call venv\Scripts\activate
    set FLASK_APP=webcalculator.app:create_app
    set FLASK_ENV=development
    python -m flask run
    ```
- Note: This uses flask run to use create_app factory.

Step 19: Run the app for manual verification
- Commands:
  ```powershell
  venv\Scripts\activate
  set FLASK_APP=webcalculator.app:create_app
  set FLASK_ENV=development
  python -m flask run
  ```
- Visit http://127.0.0.1:5000/ and verify calculator works.

Step 20: Run tests
- Commands:
  ```powershell
  venv\Scripts\activate
  pytest -q
  ```
- Validation: All tests should pass.

Step 21: Add logging and error handling improvements
- Ensure logs/webcalculator.log file created. Add example log messages in exception handlers.

Step 22: (Optional) Measure coverage
- Commands:
  ```powershell
  coverage run -m pytest
  coverage html
  ```
- Validate coverage goal (optional target: >= 90% for this small project).

Step 23: Finalize and commit to git (optional)
- Commands:
  ```powershell
  git init
  git add .
  git commit -m "Initial webcalculator implementation"
  ```

These steps are sequential and depend on prior steps (e.g., installing deps before running tests).

---

## 8. ERROR HANDLING & VALIDATION

- Exception Hierarchy:
  - webcalculator.exceptions.ValidationError(Exception)
  - webcalculator.exceptions.CalculationError(Exception)

- Where and how to validate:
  - All user input is validated server-side in webcalculator.utils.build_request() and parse_decimal().
  - API endpoints validate content type and required fields.
  - For the web form, if invalid, redirect back to index.html with error message (HTTP 400).

- Input validation rules:
  - a and b: non-empty strings that convert to Decimal. Acceptable formats: "123", "-123.45", ".5", "0.0001". Commas optional are not supported unless code transforms them.
  - operator: normalized to one of '+', '-', '*', '/' via validate_operator().

- Error messages:
  - ValidationError messages are user-friendly:
    - "Operand 'a' is required"
    - "Operand 'a' is not a valid decimal: 'abc'"
    - "Operator 'foo' is not supported. Use one of +, -, *, /"
  - CalculationError:
    - "Division by zero"
  - Generic server errors:
    - "Internal server error" (Detailed error logged only in logs)

- Logging Strategy:
  - Use Python logging module with configurable LOG_FILE and LOG_LEVEL.
  - Log details of exceptions with stack traces at ERROR level; user messages at WARNING level.
  - Do not log raw inputs with potential secrets (there are no secrets besides SECRET_KEY) but for debugging arithmetic it's acceptable to log operands and operator for traceability at DEBUG level.

- Recovery Mechanisms:
  - For validation errors: respond with user-friendly message without stack trace.
  - For unexpected exceptions: respond with generic 500 error, log full stack trace to logs/webcalculator.log.

- Example error-handling pattern in app route:
```python
try:
    req = build_request(a_str, b_str, operator_str)
    result = calculate(req.a, req.b, req.operator, precision=config.DECIMAL_PRECISION)
    return render_template('result.html', ...)
except ValidationError as e:
    app.logger.warning("Validation error: %s", e)
    return render_template('index.html', error=str(e)), 400
except CalculationError as e:
    app.logger.warning("Calculation error: %s", e)
    return render_template('index.html', error=str(e)), 400
except Exception as e:
    app.logger.error("Unhandled error", exc_info=True)
    return render_template('index.html', error="Internal server error"), 500
```

---

## 9. TESTING STRATEGY

- Test Framework: pytest==7.3.2

- Test Coverage Target: Aim for >= 90% for core modules (calculator.py, utils.py, app routes). This project is small; high coverage is feasible.

- Unit Tests (tests/test_calculator.py):
  - test_addition_integers()
    - Inputs: a=Decimal('1'), b=Decimal('2'), '+' -> expect Decimal('3')
  - test_subtraction_decimals()
    - Inputs: a=Decimal('5.5'), b=Decimal('2.25'), '-' -> expect Decimal('3.25')
  - test_multiplication()
    - Inputs: a=Decimal('2'), b=Decimal('3'), '*' -> expect Decimal('6')
  - test_division()
    - Inputs: a=Decimal('7.5'), b=Decimal('2.5'), '/' -> expect Decimal('3')
  - test_division_by_zero_raises()
    - Expect CalculationError
  - test_invalid_operator_raises()
    - Expect CalculationError for 'x'
  - test_precision_handling()
    - E.g., 1 / 3 with precision 6 gives result with 6 significant digits.

- Unit Tests for utils (in test_calculator or new test_utils.py):
  - test_parse_decimal_valid()
  - test_parse_decimal_invalid_raises()
  - test_validate_operator_synonym()
  - test_build_request_valid_and_invalid()

- Integration Tests (tests/test_app.py):
  - test_get_index_status_code
  - test_post_calculate_success_html
  - test_api_calculate_success_json
  - test_api_invalid_input_returns_400 (invalid 'a' string)
  - test_api_division_by_zero_returns_400
  - Use Flask test client via create_app().

- Test Fixtures:
  - Use Flask app fixture for tests:
    ```python
    @pytest.fixture
    def app():
        from webcalculator.app import create_app
        app = create_app()
        app.config['TESTING'] = True
        return app

    @pytest.fixture
    def client(app):
        return app.test_client()
    ```
- Mocking Strategy:
  - Minimal mocking required since no external services.
  - If logging writes to file in tests, configure LOG_FILE to a temp path via monkeypatch or test config to avoid interfering with main logs.

- Edge cases to cover in tests:
  - Very large decimals (bignum)
  - Negative numbers
  - Inputs with leading/trailing whitespace
  - Inputs that look like floats but are strings (e.g., "1e3" -> Decimal('1E+3') acceptable)
  - Using textual operator synonyms ('add', 'subtract')

---

## 10. CONFIGURATION & ENVIRONMENT

- Environment Variables (.env)
  - SECRET_KEY: required; any string (for Flask session / CSRF safe)
  - FLASK_ENV: "development" or "production" (default recommended: development)
  - LOG_LEVEL: default "INFO"
  - LOG_FILE: default "logs/webcalculator.log"
  - DECIMAL_PRECISION: integer default 28 (Decimal precision used in calculations)

- Example .env (copy from .env.example and rename to .env):
  ```
  SECRET_KEY=my-very-secret-key
  FLASK_ENV=development
  LOG_LEVEL=DEBUG
  LOG_FILE=logs/webcalculator.log
  DECIMAL_PRECISION=28
  ```

- How config loaded:
  - webcalculator/config.py uses python-dotenv to load .env and build Config dataclass.

- Secrets Management:
  - SECRET_KEY is a secret; the .env file should not be committed to source control (.gitignore).
  - For production, use secure secret management solutions (not covered in this project).

---

## 11. USAGE EXAMPLES & DOCUMENTATION

Installation and Run (Windows exact commands):

1) Clone or copy files such that the project root is:
   C:\Users\balas\Documents\Projects\webcalculator

2) Create virtual environment:
   ```powershell
   cd "C:\Users\balas\Documents\Projects\webcalculator"
   python -m venv venv
   venv\Scripts\activate
   ```

3) Install dependencies:
   ```powershell
   pip install -r requirements.txt
   ```

4) Create .env file:
   - Copy .env.example to .env and modify SECRET_KEY.
   - Example:
     ```
     copy .env.example .env
     ```
   - Edit .env with a secure SECRET_KEY.

5) Run app:
   ```powershell
   set FLASK_APP=webcalculator.app:create_app
   set FLASK_ENV=development
   python -m flask run
   ```
   Or use run.bat:
   ```powershell
   .\run.bat
   ```

6) Visit:
   - UI: http://127.0.0.1:5000/
   - API: POST to http://127.0.0.1:5000/api/calculate

Basic usage examples:

- Web UI:
  - Enter a = 1.5, b = 2.25, operator="+", click Submit -> result page displays "1.5 + 2.25 = 3.75"

- API example (curl):
  ```powershell
  curl -X POST http://127.0.0.1:5000/api/calculate -H "Content-Type: application/json" -d "{\"a\":\"1.5\",\"b\":\"2.25\",\"operator\":\"+\"}"
  ```
  Expected JSON response:
  ```json
  {
    "status":"success",
    "a":"1.5",
    "b":"2.25",
    "operator":"+",
    "result":"3.75"
  }
  ```

Testing:
- Run tests:
  ```powershell
  pytest -q
  ```

Expected output examples:
- On success of unit tests, pytest prints dot test names; verify results.
- On visiting UI and submitting form: result page shows formatted output.

---

## 12. EDGE CASES & CONSIDERATIONS

- Known Limitations:
  - No user accounts or persistent history.
  - No input localization (commas as decimal separators not supported by default).
  - No client-side heavy validation — server-side primary.

- Performance Considerations:
  - Very small; operations are O(1). Potentially slow only for extremely huge Decimal precision but DECIMAL_PRECISION default 28 — safe.
  - If deployed, use WSGI server (gunicorn) and scale horizontally.

- Security Considerations:
  - CSRF is not implemented. For production, consider Flask-WTF with CSRF protection.
  - SECRET_KEY must be set and kept secret.
  - Limit request size to avoid DoS (not critical for this small app).
  - Do not return stack traces to clients; log them instead.

- Scalability:
  - Stateless design allows horizontal scaling easily. No database; safe to scale by load balancer.

- Edge Cases to handle:
  - Division by zero -> user-friendly error.
  - Extremely large precision requests: enforce DECIMAL_PRECISION max (e.g., capped at 50) in config loader.
  - Blank fields -> validation error.
  - Accept textual synonyms for operators to improve UX.
  - Numeric inputs with whitespace -> trim before parsing.
  - Return JSON values as strings to preserve exact Decimal representation.

---

## EXAMPLE IMPLEMENTATION SNIPPETS (Minimal, exact file content blueprint)

Below are condensed but explicit code snippets for core files. These are sufficient for a developer to implement as-is.

File: webcalculator/config.py
```python
# webcalculator/config.py
from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()  # loads .env file if present

@dataclass
class Config:
    SECRET_KEY: str
    FLASK_ENV: str
    LOG_LEVEL: str
    LOG_FILE: str
    DECIMAL_PRECISION: int

def load_config() -> Config:
    secret = os.getenv("SECRET_KEY")
    if not secret or secret == "change-me-to-a-secret":
        raise ValueError("SECRET_KEY environment variable must be set to a non-default value.")
    env = os.getenv("FLASK_ENV", "development")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    log_file = os.getenv("LOG_FILE", "logs/webcalculator.log")
    precision_str = os.getenv("DECIMAL_PRECISION", "28")
    try:
        precision = int(precision_str)
    except ValueError:
        raise ValueError("DECIMAL_PRECISION must be an integer")
    if not (1 <= precision <= 50):
        raise ValueError("DECIMAL_PRECISION must be between 1 and 50")
    return Config(
        SECRET_KEY=secret,
        FLASK_ENV=env,
        LOG_LEVEL=log_level,
        LOG_FILE=log_file,
        DECIMAL_PRECISION=precision,
    )
```

File: webcalculator/exceptions.py
```python
# webcalculator/exceptions.py
class ValidationError(Exception):
    """Raised when input parsing or validation fails."""

class CalculationError(Exception):
    """Raised for calculation-specific errors (e.g., division by zero)."""
```

File: webcalculator/utils.py
```python
# webcalculator/utils.py
from decimal import Decimal, InvalidOperation
from typing import Tuple
from webcalculator.exceptions import ValidationError
from dataclasses import dataclass

@dataclass
class CalculationRequest:
    a: Decimal
    b: Decimal
    operator: str

def parse_decimal(value: str) -> Decimal:
    if value is None:
        raise ValidationError("Input is required")
    s = str(value).strip()
    if s == "":
        raise ValidationError("Input is required")
    try:
        # We do not allow commas by default. If needed, uncomment next line to strip commas.
        # s = s.replace(',', '')
        return Decimal(s)
    except (InvalidOperation, ValueError) as e:
        raise ValidationError(f"Value '{value}' is not a valid decimal") from e

def validate_operator(op: str) -> str:
    if op is None:
        raise ValidationError("Operator is required")
    o = str(op).strip().lower()
    mapping = {
        "+": "+", "add": "+", "addition": "+", "plus": "+",
        "-": "-", "sub": "-", "subtract": "-", "minus": "-",
        "*": "*", "x": "*", "mul": "*", "multiply": "*", "times": "*",
        "/": "/", "div": "/", "divide": "/"
    }
    if o in mapping:
        return mapping[o]
    raise ValidationError(f"Operator '{op}' is not supported. Use one of +, -, *, /")

def build_request(a_str: str, b_str: str, operator_str: str) -> CalculationRequest:
    a = parse_decimal(a_str)
    b = parse_decimal(b_str)
    op = validate_operator(operator_str)
    return CalculationRequest(a=a, b=b, operator=op)
```

File: webcalculator/calculator.py
```python
# webcalculator/calculator.py
from decimal import Decimal, localcontext
from webcalculator.exceptions import CalculationError

def calculate(a: Decimal, b: Decimal, operator: str, precision: int = 28) -> Decimal:
    if operator not in ('+', '-', '*', '/'):
        raise CalculationError(f"Unsupported operator: {operator}")
    if operator == '/' and b == Decimal('0'):
        raise CalculationError("Division by zero")
    with localcontext() as ctx:
        ctx.prec = precision
        if operator == '+':
            return a + b
        elif operator == '-':
            return a - b
        elif operator == '*':
            return a * b
        elif operator == '/':
            return a / b
```

File: webcalculator/app.py
```python
# webcalculator/app.py
from flask import Flask, render_template, request, jsonify
from webcalculator.config import load_config
from webcalculator.utils import build_request
from webcalculator.calculator import calculate
from webcalculator.exceptions import ValidationError, CalculationError
import logging
import os

def create_app(config_object=None):
    config = load_config() if config_object is None else config_object
    app = Flask(__name__, template_folder=os.path.join(os.path.dirname(__file__), "templates"),
                static_folder=os.path.join(os.path.dirname(__file__), "static"))
    app.secret_key = config.SECRET_KEY

    # Logging setup
    os.makedirs(os.path.dirname(config.LOG_FILE), exist_ok=True)
    logging.basicConfig(
        level=getattr(logging, config.LOG_LEVEL.upper(), logging.INFO),
        format="%(asctime)s %(levelname)s: %(message)s",
        handlers=[logging.FileHandler(config.LOG_FILE, encoding='utf-8'), logging.StreamHandler()]
    )
    app.logger = logging.getLogger("webcalculator")

    @app.route("/", methods=["GET"])
    def index():
        return render_template("index.html")

    @app.route("/calculate", methods=["POST"])
    def calculate_route():
        a = request.form.get("a")
        b = request.form.get("b")
        operator = request.form.get("operator")
        try:
            req = build_request(a, b, operator)
            result = calculate(req.a, req.b, req.operator, precision=config.DECIMAL_PRECISION)
            return render_template("result.html", a=str(req.a), b=str(req.b), operator=req.operator, result=str(result))
        except ValidationError as e:
            app.logger.warning("Validation error: %s", e)
            return render_template("index.html", error=str(e)), 400
        except CalculationError as e:
            app.logger.warning("Calculation error: %s", e)
            return render_template("index.html", error=str(e)), 400
        except Exception as e:
            app.logger.error("Unhandled error", exc_info=True)
            return render_template("index.html", error="Internal server error"), 500

    @app.route("/api/calculate", methods=["POST"])
    def api_calculate():
        if not request.is_json:
            return jsonify({"status":"error","message":"JSON body required"}), 400
        payload = request.get_json()
        a = payload.get("a")
        b = payload.get("b")
        operator = payload.get("operator")
        try:
            req = build_request(a, b, operator)
            result = calculate(req.a, req.b, req.operator, precision=config.DECIMAL_PRECISION)
            return jsonify({
                "status": "success",
                "a": str(req.a),
                "b": str(req.b),
                "operator": req.operator,
                "result": str(result)
            })
        except ValidationError as e:
            app.logger.warning("Validation error: %s", e)
            return jsonify({"status":"error","message": str(e)}), 400
        except CalculationError as e:
            app.logger.warning("Calculation error: %s", e)
            return jsonify({"status":"error","message": str(e)}), 400
        except Exception as e:
            app.logger.error("Unhandled error", exc_info=True)
            return jsonify({"status":"error","message":"Internal server error"}), 500

    return app
```

File: webcalculator/templates/index.html (concept)
```html
<!-- webcalculator/templates/index.html -->
{% extends "base.html" %}
{% block content %}
<h1>Web Calculator</h1>
{% if error %}
  <div class="error">{{ error }}</div>
{% endif %}
<form action="/calculate" method="post">
  <label>Operand A: <input type="text" name="a" required></label><br/>
  <label>Operand B: <input type="text" name="b" required></label><br/>
  <label>Operator:
    <select name="operator">
      <option value="+">+</option>
      <option value="-">-</option>
      <option value="*">*</option>
      <option value="/">/</option>
    </select>
  </label><br/>
  <button type="submit">Calculate</button>
</form>
{% endblock %}
```

File: webcalculator/templates/result.html (concept)
```html
{% extends "base.html" %}
{% block content %}
<h1>Result</h1>
<p>{{ a }} {{ operator }} {{ b }} = <strong>{{ result }}</strong></p>
<a href="/">Back</a>
{% endblock %}
```

File: tests/test_calculator.py (concept)
```python
# tests/test_calculator.py
import pytest
from decimal import Decimal
from webcalculator.calculator import calculate
from webcalculator.exceptions import CalculationError

def test_addition_integers():
    assert calculate(Decimal('1'), Decimal('2'), '+') == Decimal('3')

def test_subtraction_decimals():
    assert calculate(Decimal('5.5'), Decimal('2.25'), '-') == Decimal('3.25')

def test_multiplication():
    assert calculate(Decimal('2'), Decimal('3'), '*') == Decimal('6')

def test_division():
    assert calculate(Decimal('7.5'), Decimal('2.5'), '/') == Decimal('3')

def test_division_by_zero_raises():
    with pytest.raises(CalculationError):
        calculate(Decimal('1'), Decimal('0'), '/')
```

File: tests/test_app.py (concept)
```python
# tests/test_app.py
import pytest
from webcalculator.app import create_app

@pytest.fixture
def app():
    app = create_app()
    app.config['TESTING'] = True
    return app

@pytest.fixture
def client(app):
    return app.test_client()

def test_get_index_status_code(client):
    res = client.get("/")
    assert res.status_code == 200

def test_api_calculate_success_json(client):
    res = client.post("/api/calculate", json={"a":"1.5","b":"2.5","operator":"+"})
    assert res.status_code == 200
    data = res.get_json()
    assert data["status"] == "success"
    assert data["result"] == "4.0"  # Depending on Decimal representation may be "4.0" or "4"
```

---

QUALITY CHECKLIST (verifications):
- All filenames above are exact and present.
- All required library versions are specified in requirements.txt.
- All function signatures in module specs have type hints (samples provided).
- All modules have clear purpose statements.
- Implementation steps are numbered (23 steps).
- Error handling is specified for each critical function and route.
- Test cases are concrete with names and behaviors.
- Configuration example provided in .env.example.
- Documentation includes working examples (curl & web UI).
- No vague instructions like "implement logic here" — concrete code scaffolding given.

If you want, I can now:
- Generate the full file contents for every file (complete Python files, exact templates and CSS) ready to paste into files.
- Or create a zip / scaffold script to auto-generate this structure and files.

Which would you prefer next?