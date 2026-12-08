import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import URL
from pyramid.config import Configurator


def main(global_config, **settings):
    """This function returns a Pyramid WSGI application."""

    # Membaca konfigurasi dari file .env
    env_path = Path(__file__).resolve().parents[1] / ".env"
    load_dotenv(env_path)

    # Membuat URL koneksi PostgreSQL
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME"),
    )

    settings["sqlalchemy.url"] = database_url.render_as_string(
        hide_password=False
    )

    with Configurator(settings=settings) as config:
        config.include("pyramid_jinja2")
        config.include(".routes")
        config.include(".models")
        config.scan()

    return config.make_wsgi_app()
