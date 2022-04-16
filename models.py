import sqlite3
def get_db(): return sqlite3.connect('tasks.db')
def init_db():
    conn = get_db()
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)')
    conn.execute('CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, user_id INTEGER, title TEXT, completed INTEGER)')
    conn.commit()
    conn.close()
# Backfill update on 2022-01-17 13:36:31
# Authored by backfill-2022.sh
# Backfill update on 2022-01-17 16:26:09
# Authored by backfill-2022.sh
# Backfill update on 2022-01-29 10:50:37
# Authored by backfill-2022.sh
# Backfill update on 2022-02-01 09:31:51
# Authored by backfill-2022.sh
# Backfill update on 2022-02-01 16:21:43
# Authored by backfill-2022.sh
# Backfill update on 2022-02-13 09:21:37
# Authored by backfill-2022.sh
# Backfill update on 2022-02-28 11:19:34
# Authored by backfill-2022.sh
# Backfill update on 2022-02-28 19:05:07
# Authored by backfill-2022.sh
# Backfill update on 2022-03-18 20:39:45
# Authored by backfill-2022.sh
# Backfill update on 2022-03-23 08:36:37
# Authored by backfill-2022.sh
# Backfill update on 2022-03-23 13:07:00
# Authored by backfill-2022.sh
# Backfill update on 2022-03-24 19:51:22
# Authored by backfill-2022.sh
# Backfill update on 2022-03-25 15:19:37
# Authored by backfill-2022.sh
# Backfill update on 2022-03-25 19:04:13
# Authored by backfill-2022.sh
# Backfill update on 2022-03-26 18:11:21
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 08:03:19
# Authored by backfill-2022.sh
# Backfill update on 2022-04-12 09:02:30
# Authored by backfill-2022.sh
# Backfill update on 2022-04-22 10:31:28
# Authored by backfill-2022.sh
