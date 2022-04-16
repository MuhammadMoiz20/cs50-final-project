from flask import Flask, render_template, request, redirect, url_for, session, flash
from models import init_db
from auth import register, login, logout
from tasks import add_task, get_tasks, complete_task, delete_task
app = Flask(__name__)
app.secret_key = 'key'
@app.route('/')
def home():
    if 'user_id' in session: return redirect(url_for('dashboard'))
    return render_template('index.html')
@app.route('/register', methods=['GET','POST'])
def reg():
    if request.method=='POST':
        u, p = request.form['username'], request.form['password']
        if len(u) < 3: flash('Username too short'); return redirect(url_for('reg'))
        if len(p) < 4: flash('Password too short'); return redirect(url_for('reg'))
        if register(u, p): flash('Registered!'); return redirect(url_for('login'))
        flash('Exists')
    return render_template('register.html')
@app.route('/login', methods=['GET','POST'])
def log():
    if request.method=='POST':
        uid = login(request.form['username'], request.form['password'])
        if uid: session['user_id']=uid; flash('Welcome!'); return redirect(url_for('dashboard'))
        flash('Invalid')
    return render_template('login.html')
@app.route('/logout')
def lg(): logout(session); return redirect(url_for('home'))
@app.route('/dashboard')
def dash(): return render_template('dashboard.html')
@app.route('/tasks')
def ts(): return render_template('tasks.html', tasks=get_tasks(session['user_id']))
@app.route('/tasks/add', methods=['POST'])
def ta(): add_task(session['user_id'], request.form['title']); flash('Added!'); return redirect(url_for('tasks'))
@app.route('/tasks/complete/<int:tid>', methods=['POST'])
def tc(): complete_task(tid, session['user_id']); flash('Done!'); return redirect(url_for('tasks'))
@app.route('/tasks/delete/<int:tid>', methods=['POST'])
def td(): delete_task(tid, session['user_id']); flash('Deleted!'); return redirect(url_for('tasks'))
if __name__=='__main__': init_db(); app.run(debug=True)
# Backfill update on 2022-01-18 20:32:57
# Authored by backfill-2022.sh
# Backfill update on 2022-01-29 15:00:42
# Authored by backfill-2022.sh
# Backfill update on 2022-01-30 18:52:13
# Authored by backfill-2022.sh
# Backfill update on 2022-02-12 19:59:03
# Authored by backfill-2022.sh
# Backfill update on 2022-02-27 17:28:10
# Authored by backfill-2022.sh
# Backfill update on 2022-02-28 09:49:40
# Authored by backfill-2022.sh
# Backfill update on 2022-02-28 10:16:12
# Authored by backfill-2022.sh
# Backfill update on 2022-02-28 19:29:08
# Authored by backfill-2022.sh
# Backfill update on 2022-03-23 12:43:10
# Authored by backfill-2022.sh
# Backfill update on 2022-03-24 10:07:19
# Authored by backfill-2022.sh
# Backfill update on 2022-03-24 16:26:49
# Authored by backfill-2022.sh
# Backfill update on 2022-03-25 13:15:49
# Authored by backfill-2022.sh
# Backfill update on 2022-03-26 13:00:25
# Authored by backfill-2022.sh
# Backfill update on 2022-03-26 19:17:28
# Authored by backfill-2022.sh
# Backfill update on 2022-04-09 13:57:05
# Authored by backfill-2022.sh
