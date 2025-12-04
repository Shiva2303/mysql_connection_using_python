from database.connection import create_connection

def show_table(table):
    conn = create_connection()
    cur = conn.cursor()
    try:
        cur.execute(f"SELECT * FROM {table};")
        rows = cur.fetchall()
        print(f"\n=== {table} ({len(rows)} rows) ===")
        for r in rows:
            print(r)
    finally:
        cur.close()
        conn.close()

if __name__ == '__main__':
    show_table('users')
    show_table('posts')
    show_table('comments')