"""Compatibility entry point.

Run this file if your teacher expects `python main.py`; it starts the Flask
website instead of the old terminal interface.
"""

from app import app


if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)
