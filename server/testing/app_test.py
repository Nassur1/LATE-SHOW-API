import json
from datetime import date
import pytest
from server.models import db, Episode, Guest, Appearance

def test_get_episodes(client, test_data):
    # test_data ensures at least one episode exists
    response = client.get('/episodes')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    assert len(data) >= 1

def test_get_episode(client, test_data):
    episode, guest, appearance = test_data

    response = client.get(f'/episodes/{episode.id}')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['id'] == episode.id
    assert 'appearances' in data
    assert len(data['appearances']) == 1
    assert data['appearances'][0]['guest_id'] == guest.id

def test_get_episode_not_found(client):
    response = client.get('/episodes/999')
    assert response.status_code == 404
    data = json.loads(response.data)
    assert 'error' in data

def test_delete_episode(client, test_data):
    episode, guest, appearance = test_data

    response = client.delete(f'/episodes/{episode.id}')
    assert response.status_code == 204

    # Confirm deletion
    response = client.get(f'/episodes/{episode.id}')
    assert response.status_code == 404

def test_delete_episode_not_found(client):
    response = client.delete('/episodes/999')
    assert response.status_code == 404

def test_get_guests(client, test_data):
    episode, guest, appearance = test_data

    response = client.get('/guests')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert isinstance(data, list)
    # ensure our guest exists
    guest_ids = [g['id'] for g in data]
    assert guest.id in guest_ids

def test_post_appearance(client, test_data):
    episode, guest, _ = test_data

    data = {'rating': 5, 'episode_id': episode.id, 'guest_id': guest.id}
    response = client.post('/appearances', json=data)
    assert response.status_code == 201
    response_data = json.loads(response.data)
    assert response_data['rating'] == 5
    assert 'episode' in response_data
    assert 'guest' in response_data

def test_post_appearance_invalid_rating(client, test_data):
    episode, guest, _ = test_data
    data = {'rating': 6, 'episode_id': episode.id, 'guest_id': guest.id}
    response = client.post('/appearances', json=data)
    assert response.status_code == 400

def test_post_appearance_missing_fields(client, test_data):
    data = {'rating': 4}
    response = client.post('/appearances', json=data)
    assert response.status_code == 400

