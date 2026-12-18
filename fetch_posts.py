import json
from pathlib import Path

import requests

URL = 'https://jsonplaceholder.typicode.com/posts'
REQUIRED_KEYS = ('userId', 'id', 'title', 'body')
OUTPUT = Path(__file__).resolve().parent / 'first_five_posts.json'


def fetch_posts():
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
    if response.status_code != 200:
        raise ValueError(f'Expected HTTP 200, got {response.status_code}')
    posts = response.json()
    if not isinstance(posts, list):
        raise ValueError('Expected a JSON array')
    count = 0
    for post in posts:
        if not isinstance(post, dict):
            raise ValueError('Expected a post object')
        for key in REQUIRED_KEYS:
            if key not in post:
                raise ValueError(f'Missing key {key} in post {post}')
        count += 1
    if count < 5:
        raise ValueError('Expected at least five posts')
    with OUTPUT.open('w', encoding='utf-8') as file:
        json.dump(posts[:5], file, indent=4, ensure_ascii=False)
    print(f'Validated {count} posts. Saved first five to {OUTPUT}')


if __name__ == '__main__':
    try:
        fetch_posts()
    except (requests.RequestException, ValueError, OSError) as error:
        raise SystemExit(f'Failed: {error}') from error
