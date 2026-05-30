from flask import Blueprint, render_template, current_app

from app.services.seo import generate_meta

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    meta = generate_meta(
        title=current_app.config["SITE_NAME"],
        description=current_app.config["SITE_DESCRIPTION"],
        url=current_app.config["SITE_URL"],
        author=current_app.config["SITE_AUTHOR"],
    )
    return render_template("index.html", meta=meta)
