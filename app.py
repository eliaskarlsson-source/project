from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import secrets
import random
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

DATABASE = 'casino.db'

# Decorator för att kräva inloggning
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Du måste logga in först', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Databashjälpfunktioner
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    c = conn.cursor()
    
    # Användartabell
    c.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password_hash TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        balance REAL DEFAULT 1000.0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )''')
    
    # Spel-tabell
    c.execute('''CREATE TABLE IF NOT EXISTS games (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        description TEXT,
        min_bet REAL DEFAULT 10.0,
        max_bet REAL DEFAULT 500.0
    )''')
    
    # Spelhistorik-tabell (för CRUD-operationer)
    c.execute('''CREATE TABLE IF NOT EXISTS game_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        game_name TEXT NOT NULL,
        bet_amount REAL NOT NULL,
        result TEXT NOT NULL,
        winnings REAL NOT NULL,
        balance_after REAL NOT NULL,
        played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        notes TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id)
    )''')
    
    # Lägg till standardspel om de inte finns
    c.execute("SELECT COUNT(*) FROM games")
    if c.fetchone()[0] == 0:
        games = [
            ('Tärningsspel', 'Kasta två tärningar och satsa på summan', 10.0, 500.0),
            ('Blackjack', 'Klassiskt kortspel mot dealern', 20.0, 1000.0),
            ('Roulette', 'Snurra hjulet och satsa på röd eller svart', 10.0, 500.0)
        ]
        c.executemany('INSERT INTO games (name, description, min_bet, max_bet) VALUES (?, ?, ?, ?)', games)
    
    conn.commit()
    conn.close()

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        
        # Validering
        if not username or not email or not password:
            flash('Alla fält måste fyllas i', 'danger')
            return render_template('register.html')
        
        if len(username) < 3:
            flash('Användarnamn måste vara minst 3 tecken', 'danger')
            return render_template('register.html')
        
        if len(password) < 6:
            flash('Lösenord måste vara minst 6 tecken', 'danger')
            return render_template('register.html')
        
        if password != confirm_password:
            flash('Lösenorden matchar inte', 'danger')
            return render_template('register.html')
        
        conn = get_db_connection()
        try:
            password_hash = generate_password_hash(password)
            conn.execute('INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
                        (username, email, password_hash))
            conn.commit()
            flash('Registrering lyckades! Du kan nu logga in.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Användarnamn eller e-post finns redan', 'danger')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        
        if not username or not password:
            flash('Fyll i alla fält', 'danger')
            return render_template('login.html')
        
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        conn.close()
        
        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            flash(f'Välkommen tillbaka, {user["username"]}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Felaktigt användarnamn eller lösenord', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Du har loggats ut', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    games = conn.execute('SELECT * FROM games').fetchall()
    recent_games = conn.execute(
        'SELECT * FROM game_history WHERE user_id = ? ORDER BY played_at DESC LIMIT 5',
        (session['user_id'],)
    ).fetchall()
    conn.close()
    
    return render_template('dashboard.html', user=user, games=games, recent_games=recent_games)

@app.route('/play/<game_name>')
@login_required
def play_game(game_name):
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    game = conn.execute('SELECT * FROM games WHERE name = ?', (game_name,)).fetchone()
    conn.close()
    
    if not game:
        flash('Spelet finns inte', 'danger')
        return redirect(url_for('dashboard'))
    
    return render_template('play.html', user=user, game=game, game_name=game_name)

# API-endpoints för spellogik
@app.route('/api/play/dice', methods=['POST'])
@login_required
def api_play_dice():
    data = request.get_json()
    bet_amount = float(data.get('bet_amount', 0))
    guess = int(data.get('guess', 7))
    
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    
    if bet_amount < 10 or bet_amount > 500:
        conn.close()
        return jsonify({'error': 'Ogiltigt insatsbelopp'}), 400
    
    if user['balance'] < bet_amount:
        conn.close()
        return jsonify({'error': 'Otillräckligt saldo'}), 400
    
    # Kasta tärningarna
    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)
    total = dice1 + dice2
    
    # Beräkna vinst
    if total == guess:
        winnings = bet_amount * 5  # 5x vinst vid exakt gissning
        result = 'win'
    elif abs(total - guess) == 1:
        winnings = bet_amount * 2  # 2x vinst om nära
        result = 'near_win'
    else:
        winnings = -bet_amount
        result = 'loss'
    
    new_balance = user['balance'] + winnings
    
    # Uppdatera användarens saldo
    conn.execute('UPDATE users SET balance = ? WHERE id = ?', (new_balance, session['user_id']))
    
    # Spara i historik
    conn.execute('''INSERT INTO game_history 
        (user_id, game_name, bet_amount, result, winnings, balance_after) 
        VALUES (?, ?, ?, ?, ?, ?)''',
        (session['user_id'], 'Tärningsspel', bet_amount, result, winnings, new_balance))
    
    conn.commit()
    conn.close()
    
    return jsonify({
        'dice1': dice1,
        'dice2': dice2,
        'total': total,
        'result': result,
        'winnings': winnings,
        'new_balance': new_balance
    })

@app.route('/api/play/blackjack', methods=['POST'])
@login_required
def api_play_blackjack():
    data = request.get_json()
    action = data.get('action')
    bet_amount = float(data.get('bet_amount', 0))
    
    conn = get_db_connection()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    
    if action == 'start':
        if bet_amount < 20 or bet_amount > 1000:
            conn.close()
            return jsonify({'error': 'Ogiltigt insatsbelopp'}), 400
        
        if user['balance'] < bet_amount:
            conn.close()
            return jsonify({'error': 'Otillräckligt saldo'}), 400
        
        # Dela kort
        player_cards = [random.randint(1, 11), random.randint(1, 11)]
        dealer_cards = [random.randint(1, 11), random.randint(1, 11)]
        
        # Spara i session
        session['blackjack_bet'] = bet_amount
        session['blackjack_player'] = player_cards
        session['blackjack_dealer'] = dealer_cards
        
        conn.close()
        
        return jsonify({
            'player_cards': player_cards,
            'player_total': sum(player_cards),
            'dealer_cards': [dealer_cards[0]],
            'dealer_total': dealer_cards[0]
        })
    
    elif action == 'hit':
        player_cards = session.get('blackjack_player', [])
        new_card = random.randint(1, 11)
        player_cards.append(new_card)
        session['blackjack_player'] = player_cards
        player_total = sum(player_cards)
        
        conn.close()
        
        if player_total > 21:
            return jsonify({
                'player_cards': player_cards,
                'player_total': player_total,
                'bust': True
            })
        
        return jsonify({
            'player_cards': player_cards,
            'player_total': player_total,
            'bust': False
        })
    
    elif action == 'stand':
        player_cards = session.get('blackjack_player', [])
        dealer_cards = session.get('blackjack_dealer', [])
        bet_amount = session.get('blackjack_bet', 0)
        
        # Dealern drar kort tills 17+
        while sum(dealer_cards) < 17:
            dealer_cards.append(random.randint(1, 11))
        
        player_total = sum(player_cards)
        dealer_total = sum(dealer_cards)
        
        # Avgör vinnare
        if dealer_total > 21 or player_total > dealer_total:
            result = 'win'
            winnings = bet_amount * 2
        elif player_total == dealer_total:
            result = 'push'
            winnings = 0
        else:
            result = 'loss'
            winnings = -bet_amount
        
        new_balance = user['balance'] + winnings
        
        # Uppdatera saldo
        conn.execute('UPDATE users SET balance = ? WHERE id = ?', (new_balance, session['user_id']))
        
        # Spara i historik
        conn.execute('''INSERT INTO game_history 
            (user_id, game_name, bet_amount, result, winnings, balance_after) 
            VALUES (?, ?, ?, ?, ?, ?)''',
            (session['user_id'], 'Blackjack', bet_amount, result, winnings, new_balance))
        
        conn.commit()
        conn.close()
        
        # Rensa session
        session.pop('blackjack_bet', None)
        session.pop('blackjack_player', None)
        session.pop('blackjack_dealer', None)
        
        return jsonify({
            'player_cards': player_cards,
            'player_total': player_total,
            'dealer_cards': dealer_cards,
            'dealer_total': dealer_total,
            'result': result,
            'winnings': winnings,
            'new_balance': new_balance
        })
    
    conn.close()
    return jsonify({'error': 'Ogiltig action'}), 400

# CRUD för spelhistorik
@app.route('/history')
@login_required
def history():
    conn = get_db_connection()
    games = conn.execute(
        'SELECT * FROM game_history WHERE user_id = ? ORDER BY played_at DESC',
        (session['user_id'],)
    ).fetchall()
    conn.close()
    
    return render_template('history.html', games=games)

@app.route('/history/add', methods=['GET', 'POST'])
@login_required
def add_history():
    if request.method == 'POST':
        game_name = request.form.get('game_name', '').strip()
        bet_amount = float(request.form.get('bet_amount', 0))
        result = request.form.get('result', '').strip()
        winnings = float(request.form.get('winnings', 0))
        notes = request.form.get('notes', '').strip()
        
        conn = get_db_connection()
        user = conn.execute('SELECT balance FROM users WHERE id = ?', (session['user_id'],)).fetchone()
        balance_after = user['balance']
        
        conn.execute('''INSERT INTO game_history 
            (user_id, game_name, bet_amount, result, winnings, balance_after, notes) 
            VALUES (?, ?, ?, ?, ?, ?, ?)''',
            (session['user_id'], game_name, bet_amount, result, winnings, balance_after, notes))
        conn.commit()
        conn.close()
        
        flash('Spelhistorik tillagd', 'success')
        return redirect(url_for('history'))
    
    return render_template('add_history.html')

@app.route('/history/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_history(id):
    conn = get_db_connection()
    game = conn.execute('SELECT * FROM game_history WHERE id = ? AND user_id = ?', 
                       (id, session['user_id'])).fetchone()
    
    if not game:
        flash('Spelhistorik hittades inte', 'danger')
        conn.close()
        return redirect(url_for('history'))
    
    if request.method == 'POST':
        notes = request.form.get('notes', '').strip()
        
        conn.execute('UPDATE game_history SET notes = ? WHERE id = ? AND user_id = ?',
                    (notes, id, session['user_id']))
        conn.commit()
        conn.close()
        
        flash('Spelhistorik uppdaterad', 'success')
        return redirect(url_for('history'))
    
    conn.close()
    return render_template('edit_history.html', game=game)

@app.route('/history/delete/<int:id>', methods=['POST'])
@login_required
def delete_history(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM game_history WHERE id = ? AND user_id = ?', 
                (id, session['user_id']))
    conn.commit()
    conn.close()
    
    flash('Spelhistorik raderad', 'success')
    return redirect(url_for('history'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
