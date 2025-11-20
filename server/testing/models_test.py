import pytest
from server.app import db
from server.models import Episode, Guest, Appearance

def test_episode_guest_relationship(test_data):
    episode, guest, appearance = test_data
    # Episode should have 1 appearance
    assert len(episode.appearances) == 1
    # The guest linked to that appearance
    assert episode.appearances[0].guest.name == guest.name
    # Check guest's appearances too
    assert len(guest.appearances) == 1
    assert guest.appearances[0].episode.number == episode.number

def test_rating_validation(test_data):
    episode, guest, _ = test_data
    # rating > 5 should raise ValueError
    with pytest.raises(ValueError):
        Appearance(rating=6, episode_id=episode.id, guest_id=guest.id)
    with pytest.raises(ValueError):
        Appearance(rating=0, episode_id=episode.id, guest_id=guest.id)

def test_cascade_delete(test_data):
    episode, guest, appearance = test_data
    appearances_before = Appearance.query.count()
    db.session.delete(episode)
    db.session.commit()
    appearances_after = Appearance.query.count()
    # deleting the episode should also delete the appearance
    assert appearances_after == appearances_before - 1
    # episode is gone
    assert Episode.query.get(episode.id) is None
