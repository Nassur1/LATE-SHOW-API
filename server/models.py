from server.database import db
from datetime import date

class Episode(db.Model):
    __tablename__ = 'episodes'
    __table_args__ = {'extend_existing': True}

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    number = db.Column(db.Integer, nullable=False, unique=True)

    appearances = db.relationship(
        'Appearance',
        back_populates='episode',
        cascade='all, delete-orphan'
    )

    def to_dict(self, only=None):
        if only:
            data = {k: getattr(self, k) for k in only}
            if 'date' in data and isinstance(data['date'], date):
                data['date'] = data['date'].isoformat()
            return data

        return {
            'id': self.id,
            'date': self.date.isoformat(),
            'number': self.number,
            'appearances': [
                a.to_dict(only=['id', 'rating', 'guest_id'])
                for a in self.appearances
            ]
        }


class Guest(db.Model):
    __tablename__ = 'guests'
    __table_args__ = {'extend_existing': True}

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    occupation = db.Column(db.String, nullable=False)

    appearances = db.relationship(
        'Appearance',
        back_populates='guest',
        cascade='all, delete-orphan'
    )

    def to_dict(self, only=None):
        if only:
            return {k: getattr(self, k) for k in only}

        return {
            'id': self.id,
            'name': self.name,
            'occupation': self.occupation,
            'appearances': [
                a.to_dict(only=['id', 'rating', 'episode_id'])
                for a in self.appearances
            ]
        }


class Appearance(db.Model):
    __tablename__ = 'appearances'
    __table_args__ = {'extend_existing': True}

    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer, nullable=False)

    episode_id = db.Column(db.Integer, db.ForeignKey('episodes.id'), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey('guests.id'), nullable=False)

    episode = db.relationship('Episode', back_populates='appearances')
    guest = db.relationship('Guest', back_populates='appearances')

    def __init__(self, rating, episode_id, guest_id):
        if not (1 <= rating <= 5):
            raise ValueError("Rating must be between 1 and 5")
        self.rating = rating
        self.episode_id = episode_id
        self.guest_id = guest_id

    def to_dict(self, only=None):
        if only:
            return {k: getattr(self, k) for k in only}

        return {
            'id': self.id,
            'rating': self.rating,
            'episode_id': self.episode_id,
            'guest_id': self.guest_id,
            'episode': self.episode.to_dict(only=['id', 'date', 'number']) if self.episode else None,
            'guest': self.guest.to_dict(only=['id', 'name', 'occupation']) if self.guest else None
        }


# ------------------------------
# Helper to create test data
# ------------------------------
def create_test_data():
    """Create an episode, guest, and appearance for tests."""
    episode = Episode(number=1, date=date.today())
    guest = Guest(name="John Doe", occupation="Comedian")
    db.session.add_all([episode, guest])
    db.session.commit()

    appearance = Appearance(rating=5, episode_id=episode.id, guest_id=guest.id)
    db.session.add(appearance)
    db.session.commit()

    return episode, guest, appearance
