"""
Database Configuration and Session Management

This module provides the SQLAlchemy database instance and initialization commands.
Part of the Data Access Layer.
"""

from flask_sqlalchemy import SQLAlchemy
import click

db = SQLAlchemy()


@click.command("init-db")
def init_db_command():
    """Create all tables for the POS schema."""
    from . import models  # noqa: F401  # ensure models are imported

    db.create_all()
    click.echo("Initialized the database.")


