# AKB48 Member API - System Design

## 1. Problem Statement & Requirements
### Problem Statement
A REST API providing historical data for the Japanese idol group AKB48, specifically focused on the **Original Generations 1, 2, and 3**. It tracks member profiles, debut teams, and strictly accurate A-side Senbatsu participation.

### Functional Requirements
- **Member Directory**: Retrieve profiles for all 51 original members.
- **Lineage Integrity**: Members are locked to their debut teams (A, K, B).
- **Senbatsu Archives**: Access accurate participation lists for the first 34 major singles (Indies to *Koi Suru Fortune Cookie*).
- **Royal Court (Rankings)**: Rank members by their total count of title-track appearances.
- **Search & Filter**: Filter members by team or search by name.

## 2. Architecture
### Tech Stack
- **Framework**: Flask (Python)
- **Database**: SQLite3
- **CORS**: Enabled for frontend integration.
- **Testing**: Pytest

### Endpoints
- `GET /members`: List all original members.
- `GET /members/<id>`: Get detailed profile with Senbatsu history.
- `GET /members/rankings`: Get the "Royal Court" ranked by participations.
- `GET /senbatsu`: List all 34 archived singles.
- `GET /senbatsu/<id>/members`: List title-track participants for a specific single.

## 3. Data Model
- **Member**: name, name_jp (Kanji), original team, generation, profile_pic URL.
- **Senbatsu**: single name.
- **Member_Senbatsu**: Many-to-Many relationship tracking title-track appearances.

## 4. Deployment & Public Access
To publish this API so it can be accessed by the wiki or other apps:

### Deployment via Render (Recommended)
1. Create a GitHub repository and push this code.
2. Sign up at [Render.com](https://render.com).
3. Create a new **Web Service** and connect your repository.
4. Set the **Start Command** to: `gunicorn app:app` (ensure `gunicorn` is in `requirements.txt`).
5. Once deployed, Render will provide a public URL (e.g., `https://akb48-api.onrender.com`).

### Updating the Wiki
Once deployed, change the `API_URL` in your `wiki.html` to your new public Render URL:
```javascript
const API_URL = 'https://your-public-app-name.onrender.com';
```

## 5. Development
### How to Run Locally
1. `pip install -r requirements.txt`
2. `python app.py`

### How to Run Tests
`python -m pytest tests/test_api.py`
