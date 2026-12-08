"""Pyramid bootstrap environment."""
import os
from pathlib import Path

from alembic import context
from dotenv import load_dotenv
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import URL, engine_from_config

from products_api.models.meta import Base

config = context.config

setup_logging(config.config_file_name)

# Ambil pengaturan Pyramid
settings = get_appsettings(config.config_file_name)

# Jika menjalankan pytest, gunakan database testing.sqlite
if Path(config.config_file_name).name != "testing.ini":
    env_path = Path(__file__).resolve().parents[2] / ".env"
    load_dotenv(env_path)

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

target_metadata = Base.metadata


def run_migrations_offline():
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    context.configure(url=settings['sqlalchemy.url'])
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    engine = engine_from_config(settings, prefix='sqlalchemy.')

    connection = engine.connect()
    context.configure(
        connection=connection,
        target_metadata=target_metadata
    )

    try:
        with context.begin_transaction():
            context.run_migrations()
    finally:
        connection.close()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
