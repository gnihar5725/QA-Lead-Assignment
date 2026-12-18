import pytest
from jsonschema import validate

POSTS_SCHEMA = {
    'type': 'array',
    'minItems': 1,
    'items': {
        'type': 'object',
        'required': ['userId', 'id', 'title', 'body'],
        'properties': {
            'userId': {'type': 'integer'},
            'id': {'type': 'integer'},
            'title': {'type': 'string'},
            'body': {'type': 'string'},
        },
    },
}


def test_posts_status(posts_response):
    assert posts_response.status_code == 200


def test_posts_response_time(posts_response):
    assert posts_response.status_code == 200
    elapsed = posts_response.elapsed.total_seconds()
    assert elapsed < 2, f'Response took {elapsed:.3f} seconds'


def test_posts_schema(posts_response):
    assert posts_response.status_code == 200
    validate(instance=posts_response.json(), schema=POSTS_SCHEMA)


@pytest.mark.parametrize('endpoint, required_keys', [
    ('/posts', ('userId', 'id', 'title', 'body')),
    ('/comments', ('postId', 'id', 'name', 'email', 'body')),
    ('/users', ('id', 'name', 'username', 'email')),
])
def test_multiple_endpoints(api_session, api_base_url, endpoint, required_keys):
    response = api_session.get(f'{api_base_url}{endpoint}', timeout=10)
    assert response.status_code == 200, f'{endpoint}: {response.status_code}'
    data = response.json()
    assert isinstance(data, list) and data, f'{endpoint}: expected nonempty array'
    for item in data:
        assert isinstance(item, dict)
        for key in required_keys:
            assert key in item, f'{endpoint}: missing {key}'
