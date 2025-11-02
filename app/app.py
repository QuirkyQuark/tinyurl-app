from flask import Flask, request, render_template, jsonify
from sqlalchemy.orm import Session
from models.url import URL
import os
from dotenv import load_dotenv
from routes.api import api_bp


load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "fallback_key")

app.register_blueprint(api_bp)

# Home page route
@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
