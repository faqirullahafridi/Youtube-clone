import pytest
from app import app, db

@pytest.fixture
def app_context():
    with app.app_context():
        yield app

@pytest.fixture
def db_context():
    with app.app_context():
        db.create_all()
        yield db
        db.drop_all()