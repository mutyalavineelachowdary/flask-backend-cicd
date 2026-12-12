import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_home(client):
    res = client.get('/')
    assert res.status_code == 200
    data = res.get_json()
    assert data['status'] == 'healthy'
    assert data['candidate'] == 'Vineela Mutyala'

def test_api_status(client):
    res = client.get('/api/status')
    assert res.status_code == 200
    data = res.get_json()
    assert data['status'] == 'online'
    assert 'Flask' in data['service']

def test_health(client):
    res = client.get('/health')
    assert res.status_code == 200
    data = res.get_json()
    assert data['healthy'] is True
