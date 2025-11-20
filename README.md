# Late Show API

A Flask-based REST API for managing Late Show episodes, guests, and appearances.

## Setup

1. Create virtual environment:
   ```bash
   python3 -m venv env
   ```

2. Activate virtual environment:
   - On macOS/Linux: `source env/bin/activate`
   - On Windows: `env\Scripts\activate`

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Initialize database:
   ```bash
   export FLASK_APP=server/app.py
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

5. Seed database:
   ```bash
   python server/seed.py
   ```

6. Run the application:
   ```bash
   python server/app.py
   ```

The API will be available at http://localhost:5555

## API Endpoints

- `GET /episodes` - List all episodes
- `GET /episodes/<id>` - Get episode with appearances
- `DELETE /episodes/<id>` - Delete episode and appearances
- `GET /guests` - List all guests
- `POST /appearances` - Create new appearance

## Testing

Run tests with:
```bash
pytest
