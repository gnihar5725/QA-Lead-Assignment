import pytest
import requests


@pytest.fixture(scope='session')
def api_base_url():
    return 'https://jsonplaceholder.typicode.com'


@pytest.fixture(scope='session')
def api_session():
    with requests.Session() as session:
        yield session


@pytest.fixture(scope='module')
def posts_response(api_session, api_base_url):
    return api_session.get(f'{api_base_url}/posts', timeout=10)
