from .app import app, db
from .models import Episode, Guest, Appearance
from datetime import datetime

with app.app_context():
    db.drop_all()
    db.create_all()

    # Create episodes with proper date objects
    episode1 = Episode(
        date=datetime.strptime('1/11/99', '%m/%d/%y').date(),
        number=1
    )
    episode2 = Episode(
        date=datetime.strptime('1/12/99', '%m/%d/%y').date(),
        number=2
    )
    db.session.add_all([episode1, episode2])
    db.session.commit()

    # Create guests
    guest1 = Guest(name='Michael J. Fox', occupation='actor')
    guest2 = Guest(name='Sandra Bernhard', occupation='Comedian')
    guest3 = Guest(name='Tracey Ullman', occupation='television actress')
    db.session.add_all([guest1, guest2, guest3])
    db.session.commit()

    # Create appearances with relationships (not raw IDs)
    appearance1 = Appearance(rating=4, episode=episode1, guest=guest1)
    appearance2 = Appearance(rating=5, episode=episode2, guest=guest3)

    db.session.add_all([appearance1, appearance2])
    db.session.commit()

    print("Database seeded successfully!")

