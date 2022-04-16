from models import get_db
def add_task(uid, title):
    conn = get_db()
    conn.execute('INSERT INTO tasks (user_id, title) VALUES (?, ?)', (uid, title))
    conn.commit()
    conn.close()
def get_tasks(uid):
    conn = get_db()
    tasks = conn.execute('SELECT * FROM tasks WHERE user_id = ?', (uid,)).fetchall()
    conn.close()
    return tasks
def complete_task(tid, uid):
    conn = get_db()
    conn.execute('UPDATE tasks SET completed=1 WHERE id=? AND user_id=?', (tid, uid))
    conn.commit()
    conn.close()
def delete_task(tid, uid):
    conn = get_db()
    conn.execute('DELETE FROM tasks WHERE id=? AND user_id=?', (tid, uid))
    conn.commit()
    conn.close()
# Backfill update on 2022-01-16 15:06:02
# Authored by backfill-2022.sh
# Backfill update on 2022-01-17 09:01:37
# Authored by backfill-2022.sh
# Backfill update on 2022-01-17 09:19:10
# Authored by backfill-2022.sh
# Backfill update on 2022-01-18 13:51:54
# Authored by backfill-2022.sh
# Backfill update on 2022-01-29 09:52:19
# Authored by backfill-2022.sh
# Backfill update on 2022-01-29 19:51:15
# Authored by backfill-2022.sh
# Backfill update on 2022-01-30 10:57:47
# Authored by backfill-2022.sh
# Backfill update on 2022-01-30 14:16:49
# Authored by backfill-2022.sh
# Backfill update on 2022-02-15 18:29:46
# Authored by backfill-2022.sh
# Backfill update on 2022-02-28 18:34:47
# Authored by backfill-2022.sh
# Backfill update on 2022-03-23 19:23:33
# Authored by backfill-2022.sh
# Backfill update on 2022-03-26 08:40:04
# Authored by backfill-2022.sh
