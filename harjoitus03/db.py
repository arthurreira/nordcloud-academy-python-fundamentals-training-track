import sqlite3

con = sqlite3.connect("Analytics.db")
cur = con.cursor()

# Create table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS analytics (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    site_id INTEGER NOT NULL,
    url TEXT,
    referrer TEXT,
    user_agent TEXT,
    ip TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

#if table was created, rowcount will be -1; if it already exists, it will be 0
if cur.rowcount > 0:
    print("Table created!")
else:
    print("Table already exists.")

def add_event(site_id, url, ref, ua, ip):
    cur.execute("""
        INSERT INTO analytics (site_id, url, referrer, user_agent, ip)
        VALUES (?, ?, ?, ?, ?)
    """, (site_id, url, ref, ua, ip))

    con.commit()  
    print("Event added!")




def get_db():
    return con, cur


