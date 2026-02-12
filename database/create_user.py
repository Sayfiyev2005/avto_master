from sqlite3 import connect as c

lt = "database/user.db"
def create_user_tb():
    with c(lt) as conn:
        cur = conn.cursor()
        cur.execute("DROP TABLE IF EXISTS users;")
        cur.execute("DROP TABLE IF EXISTS masters;")
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                telegram_id INTEGER UNIQUE,
                name TEXT,
                phone_number TEXT
            );
            """
        )
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS masters (
                user_id INTEGER PRIMARY KEY
            );
            """
        )
        conn.commit()

# ========== USER ============== #
def insert_user_tb(telegram_id, name):
    with c(lt) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO users (name, telegram_id) VALUES (?,?);
            """,(name,telegram_id)
        )
        conn.commit()

def insert_phone_number(telegram_id, phone_number):
    with c(lt) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            UPDATE users SET phone_number=? WHERE telegram_id=?;
            """,(phone_number,telegram_id)
        )
        conn.commit()

def select_user_tb():
    with c(lt) as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM users;")
        users = cur.fetchall()
        return users

def get_user(telegram_id):
    with c(lt) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT id FROM users WHERE telegram_id=?;
            """,(telegram_id,)
        )
        return cur.fetchone()[0]

# ========== MASTER ============ #
m_loc = "database/master.db"
def create_master_tb():
    with c(m_loc) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS masters (
                id INTEGER PRIMARY KEY,
                lat REAL,
                lon REAL
            );
            """
        )
        conn.commit()
def insert_location(user_id,lat,lon):
    with c(m_loc) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO masters (id,lat, lon) VALUES (?,?,?);
            """,(user_id,lat,lon)
        )
        conn.commit()

def show_location(user_id):
    with c(m_loc) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT lat,lon FROM masters WHERE id=?;
            """,(user_id,)
        )
        return cur.fetchone()


# ============= customer ============== #
