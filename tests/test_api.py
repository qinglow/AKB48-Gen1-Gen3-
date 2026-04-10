import pytest
import os
import tempfile
from app import create_app

@pytest.fixture
def app():
    db_fd, db_path = tempfile.mkstemp()
    
    app = create_app({
        'TESTING': True,
        'DATABASE': db_path,
    })

    yield app

    os.close(db_fd)
    os.unlink(db_path)

@pytest.fixture
def client(app):
    return app.test_client()

def test_get_all_members(client):
    response = client.get('/members')
    assert response.status_code == 200
    assert response.is_json
    assert isinstance(response.get_json(), list)

def test_get_non_existent_member(client):
    response = client.get('/members/999')
    assert response.status_code == 404

def test_post_valid_member(client):
    data = {"name": "Test Member", "team": "Team A", "generation": 1}
    response = client.post('/members', json=data)
    assert response.status_code == 201
    assert response.get_json()["message"] == "Member added successfully"
    assert "id" in response.get_json()

def test_filter_by_team(client):
    # Count existing Team A members from seed
    response_initial = client.get('/members?team=Team A')
    initial_count = len(response_initial.get_json())

    client.post('/members', json={"name": "M1", "team": "Team A", "generation": 1})
    client.post('/members', json={"name": "M2", "team": "Team K", "generation": 2})
    client.post('/members', json={"name": "M3", "team": "Team A", "generation": 3})

    response = client.get('/members?team=Team A')
    assert response.status_code == 200
    members = response.get_json()
    assert len(members) == initial_count + 2
    for m in members:
        assert m["team"] == "Team A"

def test_full_flow(client):
    data = {"name": "Integration Member", "team": "Team B", "generation": 3}
    post_response = client.post('/members', json=data)
    assert post_response.status_code == 201
    member_id = post_response.get_json()["id"]

    get_response = client.get(f'/members/{member_id}')
    assert get_response.status_code == 200
    member = get_response.get_json()
    assert member["name"] == "Integration Member"
    assert member["team"] == "Team B"
    assert member["generation"] == 3
def test_senbatsu_participations(client):
    # Tomomi Itano should have 32 participations based on accurate logic
    response = client.get('/members/1')
    assert response.status_code == 200
    member = response.get_json()
    assert "senbatsu" in member
    assert len(member["senbatsu"]) == 32

def test_get_senbatsu_list(client):
    response = client.get('/senbatsu')
    assert response.status_code == 200
    senbatsu = response.get_json()
    assert len(senbatsu) == 34
    assert senbatsu[0]["name"] == "Sakura no Hanabiratachi"

def test_get_senbatsu_members(client):
    # Sakura no Hanabiratachi (ID 1) should have members
    response = client.get('/senbatsu/1/members')
    assert response.status_code == 200
    members = response.get_json()
    assert len(members) > 0

def test_get_rankings(client):
    response = client.get('/members/rankings')
    assert response.status_code == 200
    rankings = response.get_json()
    assert len(rankings) > 0
    # Top member (Haruna Kojima) should have 33 participations in this accurate seed
    assert rankings[0]["count"] == 33