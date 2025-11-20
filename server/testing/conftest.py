import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import pytest
from server.app import app as flask_app, db
from server.models import create_test_data

@pytest.fixture(scope='session')
def app():
    """Create and configure a new app instance for tests."""
    flask_app.config.update(
        TESTING=True,
        SQLALCHEMY_DATABASE_URI='sqlite:///:memory:',
        SQLALCHEMY_TRACK_MODIFICATIONS=False
    )
    with flask_app.app_context():
        db.create_all()
        yield flask_app
        db.drop_all()

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def test_data(app):
    """Create an episode, guest, and appearance for tests."""
    with app.app_context():
        episode, guest, appearance = create_test_data()
        yield episode, guest, appearance
        # Clean up for the next test
        db.session.remove()
        db.drop_all()
        db.create_all()
