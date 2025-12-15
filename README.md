# 🎰 Casino Royale - Online Mikro-Casino

Ett interaktivt online-casino byggt med Flask, SQLite och modern webbdesign. Projektet kombinerar kunskaper från Gränssnittsdesign, Webbutveckling 2 och Webbserverprogrammering 1.

## 🎮 Funktioner

- **Användarautentisering**: Säker inloggning och registrering med hashade lösenord
- **Två spel**:
  - 🎲 **Tärningsspel**: Gissa summan av två tärningar (5x vinst vid perfekt, 2x vid nära)
  - 🃏 **Blackjack**: Klassiskt kortspel mot dealern
- **Spelhistorik med CRUD**: Visa, skapa, redigera och radera spelhistorik
- **Realtids saldo**: Automatisk uppdatering av användarens saldo
- **Responsiv design**: Fungerar perfekt på mobil, surfplatta och desktop
- **Tillgänglighet**: ARIA-labels, keyboard navigation och semantisk HTML

## 🎨 Design

Designen är inspirerad av Unibet och följer moderna designprinciper:

- **Färgschema**: Mörkt tema med gröna (#00d084) och guld (#ffd700) accenter
- **Typografi**: Modern sans-serif för läsbarhet
- **Layout**: Grid-baserad responsiv layout
- **Animationer**: Smooth transitions och CSS-animationer
- **Användarvänlighet**: Tydlig visuell feedback och intuitiv navigation

## 📋 Teknisk stack

### Backend
- **Flask**: Python web framework
- **SQLite**: Databashantering
- **Werkzeug**: Säker lösenordshantering
- **Sessions**: Användarautentisering

### Frontend
- **HTML5**: Semantisk markup
- **CSS3**: Custom properties, Grid, Flexbox, animationer
- **JavaScript (ES6+)**: Fetch API, async/await, DOM manipulation
- **Responsiv design**: Mobile-first approach

### Säkerhet
- Password hashing med Werkzeug
- SQL injection skydd via parameteriserade queries
- CSRF-skydd via Flask sessions
- Input validering både client-side och server-side

## 📦 Installation

### Förutsättningar
- Python 3.8 eller senare
- pip (Python package manager)

### Steg-för-steg

1. **Klona eller ladda ner projektet**
```bash
cd casino
```

2. **Skapa virtuell miljö (rekommenderas)**
```bash
python3 -m venv venv
source venv/bin/activate  # På Windows: venv\Scripts\activate
```

3. **Installera Flask**
```bash
pip install flask
```

4. **Starta applikationen**
```bash
python app.py
```

5. **Öppna i webbläsare**
```
http://localhost:5000
```

## 🎯 Användning

### Registrera dig
1. Klicka på "Registrera" i navigationen
2. Fyll i användarnamn, e-post och lösenord
3. Få 1000 kr startbonus automatiskt

### Spela spel
1. Logga in på ditt konto
2. Välj ett spel från dashboard
3. Ange din insats
4. Spela och se resultatet direkt

### Hantera spelhistorik (CRUD)
- **Visa (Read)**: Se all spelhistorik på historik-sidan
- **Skapa (Create)**: Lägg till manuella poster
- **Uppdatera (Update)**: Redigera anteckningar
- **Radera (Delete)**: Ta bort poster permanent

## 📁 Projektstruktur

```
casino/
├── app.py                 # Flask-applikation med routes och logik
├── casino.db              # SQLite-databas (skapas automatiskt)
├── static/
│   ├── css/
│   │   └── style.css      # Alla CSS-stilar med variabler
│   └── js/
│       └── main.js        # JavaScript för interaktivitet
├── templates/
│   ├── base.html          # Bas-template med navigation
│   ├── index.html         # Startsida
│   ├── register.html      # Registreringsformulär
│   ├── login.html         # Inloggningsformulär
│   ├── dashboard.html     # Användarens dashboard
│   ├── play.html          # Spelvy (tärning/blackjack)
│   ├── history.html       # Spelhistorik (Read)
│   ├── add_history.html   # Lägg till historik (Create)
│   └── edit_history.html  # Redigera historik (Update/Delete)
└── README.md              # Denna fil
```

## 🗄️ Databasstruktur

### users
- `id`: Primary key
- `username`: Unikt användarnamn
- `password_hash`: Hashat lösenord
- `email`: Unik e-post
- `balance`: Användarens saldo (default 1000.0)
- `created_at`: Registreringsdatum

### games
- `id`: Primary key
- `name`: Spelnamn
- `description`: Beskrivning
- `min_bet`: Minsta insats
- `max_bet`: Största insats

### game_history (CRUD-tabell)
- `id`: Primary key
- `user_id`: Foreign key till users
- `game_name`: Vilket spel som spelades
- `bet_amount`: Insatsbelopp
- `result`: Resultat (win/loss/push/near_win)
- `winnings`: Vinst/förlust belopp
- `balance_after`: Saldo efter spelet
- `played_at`: Tidsstämpel
- `notes`: Användaranteckningar (redigerbar)

## 🎓 Kursintegration

### Gränssnittsdesign
- ✅ Användarcentrerad design med tydlig hierarki
- ✅ Visuellt tilltalande färgschema (Unibet-inspirerat)
- ✅ Responsiv design för alla enheter
- ✅ Tillgänglighet med ARIA-labels och semantisk HTML
- ✅ Konsekvent designsystem med CSS-variabler

### Webbutveckling 2
- ✅ Interaktiv JavaScript med Fetch API
- ✅ Responsiv layout med CSS Grid och Flexbox
- ✅ Formulärhantering och client-side validering
- ✅ Organiserad kod-struktur med klasser
- ✅ Smooth animationer och transitions

### Webbserverprogrammering 1
- ✅ Flask routing med templates
- ✅ Databas CRUD-operationer (game_history)
- ✅ Autentisering med sessions och hashade lösenord
- ✅ Backend-logik för spelmekanik
- ✅ Säker felhantering och validering

## 🔒 Säkerhetsfunktioner

- **Password hashing**: Använder Werkzeug för säker lösenordslagring
- **SQL Injection skydd**: Parameteriserade queries
- **Session management**: Säkra Flask sessions
- **Input validering**: Både frontend och backend
- **CSRF-skydd**: Flask's inbyggda skydd
- **Secure cookies**: HTTPOnly cookies för sessions

## 🚀 Framtida förbättringar

- [ ] Roulette-spel
- [ ] Leaderboard
- [ ] Achievements/badges
- [ ] Transaktionshistorik
- [ ] Admin-panel
- [ ] Sociala funktioner (vänner, chat)
- [ ] PWA-funktionalitet
- [ ] Fler språk (internationalisering)

## 📱 Responsiv design

Applikationen är optimerad för:
- 📱 Mobil (320px+)
- 📱 Surfplatta (768px+)
- 💻 Desktop (1200px+)

## ♿ Tillgänglighet

- WCAG 2.1 AA-kompatibel
- Keyboard navigation
- Screen reader-vänlig
- Hög kontrast för läsbarhet
- ARIA-labels på viktiga element

## 🎮 Spelregler

### Tärningsspel
- Gissa summan av två tärningar (2-12)
- Perfekt gissning = 5x vinst
- Nära gissning (±1) = 2x vinst
- Fel gissning = förlust av insats

### Blackjack
- Kom närmare 21 än dealern utan att gå över
- Dealern stannar på 17 eller högre
- Vinst ger 2x insatsen
- Oavgjort ger tillbaka insatsen

## 👨‍💻 Utvecklare

Utvecklat som ett ämnesövergripande projektarbete för:
- Gränssnittsdesign
- Webbutveckling 2
- Webbserverprogrammering 1

## 📄 Licens

Detta projekt är skapat för utbildningssyfte.

## 🆘 Support

Vid problem eller frågor:
1. Kontrollera att Flask är installerat: `pip list | grep Flask`
2. Kontrollera att databasen finns: `ls -la casino.db`
3. Starta om servern: `Ctrl+C` och sedan `python app.py`

## 🎯 Checklista för inlämning

- ✅ Fungerande applikation
- ✅ Inloggning med hashade lösenord
- ✅ Minst 2 spel implementerade
- ✅ CRUD-operationer på game_history
- ✅ Responsiv design
- ✅ Fetch API för interaktivitet
- ✅ Databas med SQLite
- ✅ Säkerhetsaspekter (SQL-injection, hashning)
- ✅ Tillgänglighet
- ✅ Dokumentation
- ✅ README med installationsinstruktioner

---

**🎰 Lycka till och spela ansvarsfullt! 🎲**

*18+ | Stödlinjen: 020-819 100 | www.stodlinjen.se*
