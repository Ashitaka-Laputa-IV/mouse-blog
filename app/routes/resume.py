from flask import Blueprint, render_template, current_app

from app.services.content_loader import load_resume
from app.services.seo import generate_meta

resume_bp = Blueprint("resume", __name__)


@resume_bp.route("/")
def show_resume():
    content = load_resume(current_app.config["RESUME_FILE"])
    meta = generate_meta(
        title=f"Resume - {current_app.config['SITE_NAME']}",
        description="Professional resume",
        url=f"{current_app.config['SITE_URL']}/resume",
    )
    return render_template("resume.html", content=content, meta=meta)
