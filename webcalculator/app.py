"""
Flask application factory and routes for webcalculator.

Provides web UI and JSON API endpoints for calculations.
"""
from flask import Flask, render_template, request, jsonify
from typing import Optional
import logging
import os

from .config import load_config, Config
from .utils import build_request
from .calculator import calculate
from .exceptions import ValidationError, CalculationError


def _ensure_log_dir(path: str) -> None:
    try:
        directory = os.path.dirname(path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
    except Exception:
        # If logging directory cannot be created, let logging handle console output
        pass


def create_app(config_object: Optional[Config] = None) -> Flask:
    """Create and configure the Flask application.

    Args:
        config_object: Optional Config instance. If not provided, load_config() is used.
                       If load_config() fails (e.g. missing .env), a safe default configuration
                       for local testing is used but a warning is logged.

    Returns:
        Flask application instance.
    """
    # Load config with graceful fallback so tests can run without .env
    if config_object is None:
        try:
            config = load_config()
        except Exception as exc:  # catch ValueError from load_config
            # Fallback configuration for testing / development convenience
            config = Config(
                SECRET_KEY="test-secret-for-local",
                FLASK_ENV="development",
                LOG_LEVEL="DEBUG",
                LOG_FILE="logs/webcalculator.log",
                DECIMAL_PRECISION=28,
            )
            logging.getLogger(__name__).warning(
                "Falling back to default config because load_config() failed: %s", exc
            )
    else:
        config = config_object

    template_folder = os.path.join(os.path.dirname(__file__), "templates")
    static_folder = os.path.join(os.path.dirname(__file__), "static")

    app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)
    app.secret_key = config.SECRET_KEY

    # Setup logging
    _ensure_log_dir(config.LOG_FILE)
    level = getattr(logging, str(config.LOG_LEVEL).upper(), logging.INFO)
    handlers = [logging.StreamHandler()]
    try:
        file_handler = logging.FileHandler(config.LOG_FILE, encoding="utf-8")
        handlers.insert(0, file_handler)
    except Exception:
        # If file handler cannot be created, continue with console logging
        pass

    logging.basicConfig(level=level, format="%(asctime)s %(levelname)s: %(message)s", handlers=handlers)
    app.logger = logging.getLogger("webcalculator")
    app.logger.setLevel(level)

    @app.route("/", methods=["GET"])
    def index():
        """Render the calculator form UI."""
        return render_template("index.html")

    @app.route("/calculate", methods=["POST"])
    def calculate_route():
        """Handle form POST from the browser and render result or show errors."""
        a_str = request.form.get("a")
        b_str = request.form.get("b")
        operator_str = request.form.get("operator")
        try:
            req = build_request(a_str, b_str, operator_str)
            result = calculate(req.a, req.b, req.operator, precision=config.DECIMAL_PRECISION)
            return render_template("result.html", a=str(req.a), b=str(req.b), operator=req.operator, result=str(result))
        except ValidationError as e:
            app.logger.warning("Validation error: %s", e)
            return render_template("index.html", error=str(e)), 400
        except CalculationError as e:
            app.logger.warning("Calculation error: %s", e)
            return render_template("index.html", error=str(e)), 400
        except Exception as e:
            app.logger.error("Unhandled error while processing /calculate", exc_info=True)
            return render_template("index.html", error="Internal server error"), 500

    @app.route("/api/calculate", methods=["POST"])
    def api_calculate():
        """JSON API endpoint for performing calculations.

        Expected JSON body: {"a": "1.2", "b": "3", "operator": "+"}
        """
        if not request.is_json:
            return jsonify({"status": "error", "message": "JSON body required"}), 400
        payload = request.get_json()
        a_str = payload.get("a")
        b_str = payload.get("b")
        operator_str = payload.get("operator")
        try:
            req = build_request(a_str, b_str, operator_str)
            result = calculate(req.a, req.b, req.operator, precision=config.DECIMAL_PRECISION)
            return jsonify({
                "status": "success",
                "a": str(req.a),
                "b": str(req.b),
                "operator": req.operator,
                "result": str(result),
            }), 200
        except ValidationError as e:
            app.logger.warning("Validation error (API): %s", e)
            return jsonify({"status": "error", "message": str(e)}), 400
        except CalculationError as e:
            app.logger.warning("Calculation error (API): %s", e)
            return jsonify({"status": "error", "message": str(e)}), 400
        except Exception as e:
            app.logger.error("Unhandled error (API)", exc_info=True)
            return jsonify({"status": "error", "message": "Internal server error"}), 500

    return app
