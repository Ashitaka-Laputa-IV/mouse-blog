from flask import Blueprint, render_template, current_app

from app.services.github_api import fetch_github_repos
from app.services.seo import generate_meta

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/")
def list_projects():
    username = current_app.config.get("GITHUB_USERNAME", "")
    projects = fetch_github_repos(username) if username else []
    meta = generate_meta(
        title=f"Projects - {current_app.config['SITE_NAME']}",
        description="My projects",
        url=f"{current_app.config['SITE_URL']}/projects",
    )
    return render_template("projects.html", projects=projects, meta=meta)
