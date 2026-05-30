from pathlib import Path

from dotenv import load_dotenv
from flask import Flask

from app.config import Config


def create_app(config_class=Config):
    env_path = Path(__file__).resolve().parent.parent / ".env"
    load_dotenv(env_path)

    app = Flask(__name__)
    app.config.from_object(config_class)

    from app.routes.main import main_bp
    from app.routes.blog import blog_bp
    from app.routes.projects import projects_bp
    from app.routes.resume import resume_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(blog_bp, url_prefix="/blog")
    app.register_blueprint(projects_bp, url_prefix="/projects")
    app.register_blueprint(resume_bp, url_prefix="/resume")

    return app
