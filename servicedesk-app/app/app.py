from flask import Flask, jsonify, render_template, request, redirect, url_for, session
from datetime import datetime
from pathlib import Path
import sqlite3

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / 'servicedesk.db'

app = Flask(__name__, template_folder=str(BASE_DIR / 'templates'), static_folder=str(BASE_DIR / 'static'))
app.secret_key = 'servicedesk-demo-secret'


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT NOT NULL,
        category TEXT NOT NULL,
        priority TEXT NOT NULL,
        status TEXT NOT NULL DEFAULT 'Open',
        assignee TEXT DEFAULT 'Unassigned',
        created_at TEXT NOT NULL
    )''')
    # Lightweight schema migration for existing demo databases.
    columns = {row['name'] for row in conn.execute("PRAGMA table_info(tickets)").fetchall()}
    if 'updated_at' not in columns:
        conn.execute("ALTER TABLE tickets ADD COLUMN updated_at TEXT")
        conn.execute("UPDATE tickets SET updated_at = created_at WHERE updated_at IS NULL")
    if conn.execute('SELECT COUNT(*) FROM tickets').fetchone()[0] == 0:
        conn.execute('''INSERT INTO tickets(title, description, category, priority, status, assignee, created_at, updated_at)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)''',
                     ('VPN access issue', 'Unable to connect to corporate VPN.', 'Network', 'High', 'Open', 'Unassigned', datetime.now().isoformat(timespec='seconds'), datetime.now().isoformat(timespec='seconds')))
    conn.commit()
    conn.close()


def ticket_dict(row):
    return dict(row)


@app.route('/')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return redirect(url_for('dashboard'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        if username == 'admin' and password == 'admin123':
            session['user'] = username
            return redirect(url_for('dashboard'))
        error = 'Invalid username or password'
    return render_template('login.html', error=error)


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = get_db()
    recent_tickets = conn.execute('SELECT * FROM tickets ORDER BY id DESC LIMIT 5').fetchall()
    all_tickets = conn.execute('SELECT status, COUNT(*) AS cnt FROM tickets GROUP BY status').fetchall()
    conn.close()
    tickets = recent_tickets
    counts = {'Open': 0, 'In Progress': 0, 'Resolved': 0}
    for t in all_tickets:
        counts[t['status']] = t['cnt']
    return render_template('dashboard.html', tickets=tickets, counts=counts, user=session['user'])


@app.route('/tickets/new', methods=['GET', 'POST'])
def create_ticket():
    if 'user' not in session:
        return redirect(url_for('login'))
    error = None
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        category = request.form.get('category', '')
        priority = request.form.get('priority', '')
        if not title or not description or not category or not priority:
            error = 'All fields are required'
        else:
            conn = get_db()
            cur = conn.execute('''INSERT INTO tickets(title, description, category, priority, status, assignee, created_at, updated_at)
                                  VALUES (?, ?, ?, ?, 'Open', 'Unassigned', ?, ?)''',
                               (title, description, category, priority, datetime.now().isoformat(timespec='seconds'), datetime.now().isoformat(timespec='seconds')))
            ticket_id = cur.lastrowid
            conn.commit()
            conn.close()
            return redirect(url_for('ticket_detail', ticket_id=ticket_id))
    return render_template('create_ticket.html', error=error)


@app.route('/tickets')
def tickets():
    if 'user' not in session:
        return redirect(url_for('login'))

    q = request.args.get('q', '').strip()
    status = request.args.get('status', '').strip()
    priority = request.args.get('priority', '').strip()
    sort = request.args.get('sort', 'id_desc')

    conn = get_db()
    sql = 'SELECT * FROM tickets'
    clauses, params = [], []
    if q:
        clauses.append('(CAST(id AS TEXT) LIKE ? OR title LIKE ? OR description LIKE ? OR category LIKE ? OR priority LIKE ? OR status LIKE ? OR assignee LIKE ?)')
        pattern = f'%{q}%'
        params.extend([pattern] * 7)
    if status:
        clauses.append('status = ?')
        params.append(status)
    if priority:
        clauses.append('priority = ?')
        params.append(priority)
    if clauses:
        sql += ' WHERE ' + ' AND '.join(clauses)

    sort_map = {
        'id_desc': 'id DESC',
        'id_asc': 'id ASC',
        'title_asc': 'title COLLATE NOCASE ASC',
        'title_desc': 'title COLLATE NOCASE DESC',
        'priority_asc': "CASE priority WHEN 'Critical' THEN 1 WHEN 'High' THEN 2 WHEN 'Medium' THEN 3 ELSE 4 END ASC",
        'priority_desc': "CASE priority WHEN 'Critical' THEN 1 WHEN 'High' THEN 2 WHEN 'Medium' THEN 3 ELSE 4 END DESC",
        'status_asc': 'status COLLATE NOCASE ASC',
        'status_desc': 'status COLLATE NOCASE DESC',
        'created_desc': 'created_at DESC',
        'created_asc': 'created_at ASC',
    }
    sql += ' ORDER BY ' + sort_map.get(sort, 'id DESC')
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return render_template('tickets.html', tickets=rows, q=q, status=status, priority=priority, sort=sort)

@app.post('/tickets/<int:ticket_id>/delete')
def delete_ticket(ticket_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = get_db()
    cur = conn.execute('DELETE FROM tickets WHERE id=?', (ticket_id,))
    conn.commit()
    conn.close()
    if cur.rowcount == 0:
        return 'Ticket not found', 404
    return redirect(url_for('tickets', deleted=ticket_id))

@app.route('/tickets/<int:ticket_id>', methods=['GET', 'POST'])
def ticket_detail(ticket_id):
    if 'user' not in session:
        return redirect(url_for('login'))
    conn = get_db()
    if request.method == 'POST':
        status = request.form.get('status')
        priority = request.form.get('priority')
        assignee = request.form.get('assignee')
        conn.execute('UPDATE tickets SET status=?, priority=?, assignee=?, updated_at=? WHERE id=?', (status, priority, assignee, datetime.now().isoformat(timespec='seconds'), ticket_id))
        conn.commit()
    ticket = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
    conn.close()
    if not ticket:
        return 'Ticket not found', 404
    return render_template('ticket_detail.html', ticket=ticket)


# REST API
@app.route('/api/health')
def health():
    return jsonify({'status': 'UP', 'service': 'ServiceDesk Pro'})


@app.route('/api/auth/login', methods=['POST'])
def api_login():
    data = request.get_json(silent=True) or {}
    if data.get('username') == 'admin' and data.get('password') == 'admin123':
        return jsonify({'token': 'demo-token', 'user': 'admin'}), 200
    return jsonify({'error': 'Invalid credentials'}), 401


@app.route('/api/tickets', methods=['GET', 'POST'])
def api_tickets():
    conn = get_db()
    if request.method == 'GET':
        rows = conn.execute('SELECT * FROM tickets ORDER BY id DESC').fetchall()
        conn.close()
        return jsonify([ticket_dict(r) for r in rows]), 200
    data = request.get_json(silent=True) or {}
    required = ['title', 'description', 'category', 'priority']
    if any(not data.get(k) for k in required):
        conn.close()
        return jsonify({'error': 'All fields are required'}), 400
    cur = conn.execute('''INSERT INTO tickets(title, description, category, priority, status, assignee, created_at, updated_at)
                          VALUES (?, ?, ?, ?, 'Open', 'Unassigned', ?, ?)''',
                       (data['title'], data['description'], data['category'], data['priority'], datetime.now().isoformat(timespec='seconds'), datetime.now().isoformat(timespec='seconds')))
    ticket_id = cur.lastrowid
    conn.commit()
    row = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
    conn.close()
    return jsonify(ticket_dict(row)), 201


@app.route('/api/tickets/<int:ticket_id>', methods=['GET', 'PUT', 'DELETE'])
def api_ticket(ticket_id):
    conn = get_db()
    row = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
    if not row:
        conn.close()
        return jsonify({'error': 'Ticket not found'}), 404
    if request.method == 'GET':
        conn.close()
        return jsonify(ticket_dict(row)), 200
    if request.method == 'DELETE':
        conn.execute('DELETE FROM tickets WHERE id=?', (ticket_id,))
        conn.commit()
        conn.close()
        return '', 204
    data = request.get_json(silent=True) or {}
    status = data.get('status', row['status'])
    priority = data.get('priority', row['priority'])
    assignee = data.get('assignee', row['assignee'])
    conn.execute('UPDATE tickets SET status=?, priority=?, assignee=?, updated_at=? WHERE id=?', (status, priority, assignee, datetime.now().isoformat(timespec='seconds'), ticket_id))
    conn.commit()
    updated = conn.execute('SELECT * FROM tickets WHERE id=?', (ticket_id,)).fetchone()
    conn.close()
    return jsonify(ticket_dict(updated)), 200


init_db()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
