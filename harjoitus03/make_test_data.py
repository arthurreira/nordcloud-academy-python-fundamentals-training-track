# make_test_data.py
import random
import string
from db import add_event  # your existing function

# Some sample pools to randomize from
URL_PATHS = [
    "/",
    "/home",
    "/pricing",
    "/docs",
    "/docs/getting-started",
    "/blog",
    "/blog/how-to-use-our-api",
    "/contact",
    "/dashboard",
    "/dashboard/analytics",
]

REFERRERS = [
    "",  # direct
    "https://google.com",
    "https://bing.com",
    "https://news.ycombinator.com",
    "https://twitter.com",
    "https://linkedin.com",
    "https://github.com",
    "https://reddit.com",
]

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/121.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_2) AppleWebKit/605.1.15 Version/17.2 Safari/605.1.15",
    "Mozilla/5.0 (X11; Linux x86_64) Gecko/20100101 Firefox/122.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 17_2 like Mac OS X) AppleWebKit/605.1.15 Version/17.2 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 14) AppleWebKit/537.36 Chrome/121.0 Mobile Safari/537.36",
]

def random_ip():
    # Simple IPv4 generator (keeps first octet away from 0/255 for realism)
    return ".".join(str(random.randint(1, 254)) for _ in range(4))

def random_site_id():
    # If you only have a few sites, pick from 1..3; adjust as needed
    return random.randint(1, 3)

def random_url():
    # Pick a base path and occasionally add a random slug
    base = random.choice(URL_PATHS)
    if base.endswith("/") or random.random() < 0.25:
        # append a random slug sometimes: /blog/abc123
        slug = "".join(random.choices(string.ascii_lowercase + string.digits, k=6))
        return base.rstrip("/") + "/" + slug
    return base

def random_referrer():
    return random.choice(REFERRERS)

def random_user_agent():
    return random.choice(USER_AGENTS)

def generate_events(n=200):
    for _ in range(n):
        add_event(
            site_id=random_site_id(),
            url=random_url(),
            ref=random_referrer(),
            ua=random_user_agent(),
            ip=random_ip(),
        )

if __name__ == "__main__":
    # Generate 200 events by default
    generate_events(200)
    print("Inserted 200 random events ✅")