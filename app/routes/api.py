from flask import Blueprint, request, jsonify, redirect, abort
from models.url import URL
from initialize_components import database, url_shortener

api_bp = Blueprint("api", __name__)

MAX_ATTEMPTS = 3

def shortened_url_exists(shortened_url):
    with database.SessionLocal() as session:
        existing = session.query(URL).filter_by(shortened_url=shortened_url).first()
        if existing:
            return True
        return False

def original_url_get(shortened_url):
    with database.SessionLocal() as session:
        return session.query(URL).filter_by(shortened_url=shortened_url).first().original_url

def shortened_url_commit(original_url, shortened_url):
    with database.SessionLocal() as session:
        redirect_url = original_url
        if not redirect_url.startswith(("http://", "https://")):
            redirect_url = "https://" + redirect_url.strip()
        new_url = URL(original_url=original_url, 
                      shortened_url=shortened_url,
                      redirect_url=redirect_url)
        print("new_url: ", new_url)
        session.add(new_url)
        session.commit()

@api_bp.route("/api/shorten", methods=["POST"])
def shorten():
    data = request.get_json()
    url = data.get("url")
    if not url or not isinstance(url, str):
        return jsonify({"message": "ERROR: URL must be non-empty string!"})

    shortened_url = None
    for _ in range(MAX_ATTEMPTS):
        temp = url_shortener.shorten_url(url)
        if not shortened_url_exists(temp):
            shortened_url = temp
            break

    if shortened_url:
        shortened_url_commit(url, shortened_url)
        return jsonify({"message": f"Success! Shortened link is {shortened_url}"})
    return jsonify({"message": "There was an error when creating the shortened url. Please try again shortly!"})


@api_bp.route("/api/getOriginalURL", methods=["GET"])
def get_original_url():
    shortened_url = request.args.get("shortened_url", "").strip()
    if not shortened_url or not isinstance(shortened_url, str):
        return jsonify({"message": "ERROR: URL must be non-empty string!"})
    
    if not shortened_url_exists(shortened_url):
        return jsonify({"message": f"ERROR: the shortened url {shortened_url} is not found or is expired!"})
    original_url = original_url_get(shortened_url)
    return jsonify({"message": f"Success! The original url is: {original_url}"})

@api_bp.route("/api/redirect/<short_code>", methods=["GET"])
def redirect_url(short_code):
    try:
        with database.SessionLocal() as session:
            entry = session.query(URL).filter_by(shortened_url=short_code.strip()).first()
            if entry:
                return redirect(entry.redirect_url) 
            else:
                # not found
                abort(404)
    except Exception as e:
        import traceback
        traceback.print_exc()
        abort(500)