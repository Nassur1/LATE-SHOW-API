from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_restful import Api, Resource
from server.database import db
from server.models import Episode, Guest, Appearance

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)
api = Api(app)

@app.route('/')
def index():
    return 'Welcome to the Late Show API'


# ------------------------------
# Episodes Routes
# ------------------------------
@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = db.session.execute(db.select(Episode)).scalars().all()
    return jsonify([e.to_dict(only=('id', 'date', 'number')) for e in episodes]), 200

@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode(id):
    episode = db.session.get(Episode, id)
    if episode:
        return jsonify(episode.to_dict()), 200
    return jsonify({'error': 'Episode not found'}), 404

@app.route('/episodes/<int:id>', methods=['DELETE'])
def delete_episode(id):
    episode = db.session.get(Episode, id)
    if episode:
        db.session.delete(episode)
        db.session.commit()
        return '', 204
    return jsonify({'error': 'Episode not found'}), 404

# ------------------------------
# Guests Routes
# ------------------------------
@app.route('/guests', methods=['GET'])
def get_guests():
    guests = db.session.execute(db.select(Guest)).scalars().all()
    return jsonify([g.to_dict(only=('id', 'name', 'occupation')) for g in guests]), 200

# ------------------------------
# Appearances Routes
# ------------------------------
@app.route('/appearances', methods=['POST'])
def post_appearance():
    data = request.get_json()

    if not data or 'rating' not in data or 'episode_id' not in data or 'guest_id' not in data:
        return jsonify({'error': 'Missing fields'}), 400

    rating = data['rating']
    episode_id = data['episode_id']
    guest_id = data['guest_id']

    episode = db.session.get(Episode, episode_id)
    guest = db.session.get(Guest, guest_id)

    if not episode or not guest:
        return jsonify({'error': 'Invalid episode or guest id'}), 400

    try:
        appearance = Appearance(rating=rating, episode_id=episode_id, guest_id=guest_id)
    except ValueError as e:
        return jsonify({'error': str(e)}), 400

    db.session.add(appearance)
    db.session.commit()

    return jsonify({
        **appearance.to_dict(),
        "episode": episode.to_dict(only=('id', 'date', 'number')),
        "guest": guest.to_dict(only=('id', 'name', 'occupation'))
    }), 201


if __name__ == '__main__':
    app.run(port=5555)
