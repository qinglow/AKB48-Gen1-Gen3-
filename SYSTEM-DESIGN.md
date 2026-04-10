# SYSTEM-DESIGN.md

## 1. Problem Statement & Requirements
### Problem Statement
This app is a Simple REST API that provides information about the Japanese idol group AKB48. It is designed for fans and developers who want a programmatic way to access data about AKB48 members, their teams, and their generations. It solves the problem of having to manually scrape wikis or fan sites for structured data about the group.

### Requirements
#### Functional
- [ ] Feature 1: Retrieve a list of all AKB48 members.
- [ ] Feature 2: Retrieve a specific member's details by their ID.
- [ ] Feature 3: Add a new member to the database (POST request).
- [ ] Feature 4: Filter members by their Team (e.g., Team A, Team K).

#### Non-Functional
- Language: Python 3
- Framework: Flask
- No external database: Use local SQLite
- Must run locally on the developer's machine

## 2. Architecture & Tech Stack
### Tech Stack
| Layer | Choice |
|---|---|
| Language | Python 3 |
| Framework | Flask |
| Storage | SQLite |
| Testing | pytest |

### Project Structure
project/
├── app.py           # Main entry point and app initialization
├── models.py        # Database models and schema setup
├── routes.py        # API endpoints and logic
├── db.py            # Database connection and initialization
├── tests/
│   └── test_api.py  # Unit and integration tests
└── requirements.txt # Python dependencies

## 3. Data Model & API Contracts
### Data Model
#### Entities
- **Member**: 
  - `id` (Integer, Primary Key)
  - `name` (String, e.g., "Yuko Oshima")
  - `team` (String, e.g., "Team K")
  - `generation` (Integer, e.g., 2)

### API Contracts
#### GET /members
- Effect: Returns a list of all members in the database.
- Returns: `[{"id": 1, "name": "Mayu Watanabe", "team": "Team B", "generation": 3}]`

#### GET /members/<id>
- Effect: Returns a single member by their ID.
- Returns: `{"id": 1, "name": "Mayu Watanabe", "team": "Team B", "generation": 3}` (or 404 if not found)

#### GET /members?team=<team_name>
- Effect: Returns a list of members filtered by team.
- Returns: Array of member JSON objects.

#### POST /members
- Body: `{"name": "Mion Mukaichi", "team": "Team A", "generation": 15}`
- Returns: `{"message": "Member added successfully", "id": 2}` (201 Created)

## 4. Testing Procedure
### Testing Plan
#### Unit Tests
- [ ] Fetching all members returns a 200 OK status.
- [ ] Fetching a non-existent member ID returns a 404 Not Found.
- [ ] Posting valid member data successfully creates a record.
- [ ] Filtering by team returns only members of that team.

#### Integration Tests
- [ ] Full flow: POST a new member → GET that specific member by ID to verify data matches.

#### How to Run
pytest tests/ -v