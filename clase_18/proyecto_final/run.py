from os import getenv

from app.main import app

if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"], port=int(getenv("PORT", "5001")))
