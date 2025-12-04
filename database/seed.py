# ...existing code...
from database.connection import create_connection
import bcrypt
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def seed():
    conn = create_connection()
    cur = conn.cursor()
    inserted = 0
    skipped = 0
    try:
        users = [
            ('carol', 's3cret!', 'carol@example.com'),
            ('dave',  'p@ssw0rd', 'dave@example.com'),
            ('eve',   'letmein123', 'eve@example.com'),
        ]
        for username, raw_pw, email in users:
            cur.execute("SELECT id FROM users WHERE username=%s OR email=%s", (username, email))
            if cur.fetchone():
                logging.info("Skipping existing user: %s", username)
                skipped += 1
                continue
            hashed = bcrypt.hashpw(raw_pw.encode(), bcrypt.gensalt()).decode()
            cur.execute("INSERT INTO users (username,password,email) VALUES (%s,%s,%s)",
                        (username, hashed, email))
            logging.info("Inserted user: %s", username)
            inserted += 1

        conn.commit()
        logging.info("Seed complete. Inserted: %d, Skipped: %d", inserted, skipped)
    finally:
        cur.close()
        conn.close()

if __name__ == '__main__':
    seed()
# ...existing code...