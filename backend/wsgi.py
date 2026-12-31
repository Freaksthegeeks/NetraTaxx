"""Initialize the shared in-memory dataset once per Gunicorn worker."""

from app import app, load_model_and_data

load_model_and_data()
