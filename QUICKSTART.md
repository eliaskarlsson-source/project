# 🚀 Snabbstart - Casino Royale

## Kom igång på 2 minuter!

### 1. Starta servern
```bash
cd casino
python3 app.py
```

Servern startar på: **http://localhost:5000**

### 2. Öppna i webbläsare
Gå till: **http://localhost:5000**

### 3. Registrera dig
- Klicka på **"Registrera"**
- Fyll i användarnamn, e-post och lösenord
- Få 1000 kr startbonus automatiskt! 🎁

### 4. Spela!
- Välj mellan **Tärningsspel** 🎲 eller **Blackjack** 🃏
- Placera din insats
- Vinn stort!

## 🎮 Snabbkommando

**Ett kommando för att starta allt:**
```bash
cd /home/elias/project/casino && python3 app.py
```

## 🔍 Vad ska jag testa?

### ✅ Grundläggande funktioner
1. **Registrering och inloggning**
   - Skapa konto
   - Logga in
   - Logga ut

2. **Spela Tärningsspel**
   - Gå till Dashboard → Tärningsspel
   - Välj insats (10-500 kr)
   - Gissa summan (2-12)
   - Kasta tärningar!

3. **Spela Blackjack**
   - Gå till Dashboard → Blackjack
   - Välj insats (20-1000 kr)
   - Dra kort eller stanna
   - Slå dealern!

4. **CRUD på spelhistorik**
   - **Create**: Lägg till manuell spelhistorik
   - **Read**: Visa all historik med statistik
   - **Update**: Redigera anteckningar
   - **Delete**: Radera poster

### 📱 Testa responsivitet
- Ändra fönsterstorlek
- Testa på mobil (DevTools F12 → Device toolbar)
- Verifiera att allt fungerar på små skärmar

### ♿ Testa tillgänglighet
- Navigera med **Tab**-tangenten
- Testa med **keyboard** istället för mus
- Kontrollera kontrast och läsbarhet

## 🎯 Projektets mål uppfyllda

### ✅ Webbserverprogrammering 1
- Flask-applikation med routing
- SQLite-databas med 3 tabeller
- Autentisering med hashade lösenord
- Sessions och cookies
- CRUD-operationer på `game_history`
- SQL-injection skydd

### ✅ Gränssnittsdesign
- Användarcentrerad design
- Unibet-inspirerat mörkt tema
- Responsiv design (mobil/desktop)
- Visuell hierarki och feedback
- Tillgänglighet (ARIA, keyboard nav)
- Designmanual med färger och typografi

### ✅ Webbutveckling 2
- JavaScript ES6+ (klasser, async/await)
- Fetch API för backend-kommunikation
- Interaktiva spelmekanismer
- Form validering (client + server)
- CSS Grid och Flexbox
- Smooth animationer

## 📂 Projektstruktur

```
casino/
├── app.py                 # Flask backend
├── casino.db              # SQLite databas
├── requirements.txt       # Dependencies
├── README.md              # Full dokumentation
├── DESIGNMANUAL.md        # Designguide
├── static/
│   ├── css/style.css      # Alla stilar
│   └── js/main.js         # All interaktivitet
└── templates/             # 8 HTML-sidor
    ├── base.html
    ├── index.html
    ├── login.html
    ├── register.html
    ├── dashboard.html
    ├── play.html
    ├── history.html
    ├── add_history.html
    └── edit_history.html
```

## 🎲 Demo-användare (efter registrering)

Skapa din egen användare eller:
- **Användarnamn**: test
- **Lösenord**: test123
- **Saldo**: 1000 kr

## 🐛 Felsökning

### Servern startar inte?
```bash
# Kontrollera Flask
python3 -m pip install flask

# Starta igen
python3 app.py
```

### Port redan använd?
```bash
# Stäng andra Flask-appar eller ändra port i app.py:
app.run(debug=True, port=5001)
```

### CSS/JS laddas inte?
- Hårdrefresh: **Ctrl+Shift+R** (Cmd+Shift+R på Mac)
- Kolla konsolen för fel: **F12**

## 📊 Funktioner att testa

### Tärningsspel
- ✅ Insats mellan 10-500 kr
- ✅ Gissa 2-12
- ✅ 5x vinst vid exakt
- ✅ 2x vinst vid ±1
- ✅ Saldo uppdateras real-time

### Blackjack
- ✅ Insats mellan 20-1000 kr
- ✅ Hit/Stand-funktionalitet
- ✅ Dealern stannar på 17+
- ✅ 2x vinst vid vinst
- ✅ Oavgjort = återbetala

### Spelhistorik (CRUD)
- ✅ Visa alla spel
- ✅ Lägg till manuellt
- ✅ Redigera anteckningar
- ✅ Radera med bekräftelse
- ✅ Statistik (vinster/förluster)

## 🎨 Design-highlights

- **Färger**: Mörkt tema (#0a1e1a) + Grönt (#00d084) + Guld (#ffd700)
- **Typografi**: System fonts för prestanda
- **Animationer**: Smooth hover, fade-in, roll
- **Ikoner**: Emojis för universell förståelse
- **Responsivt**: Mobile-first design

## 📝 För presentation

**Visa detta flow:**
1. Startsida → Registrera → Dashboard
2. Spela Tärningsspel → Vinn/förlust
3. Spela Blackjack → Interaktivitet
4. Spelhistorik → CRUD-demo
5. Responsiv design → Mobil-vy

## 🏆 Bedömningskriterier täckt

### Gränssnittsdesign (G/VG)
- [x] Användarcentrerad design
- [x] Visuell hierarki och färg
- [x] Responsiv design
- [x] Tillgänglighet
- [x] Designmanual

### Webbutveckling 2 (G/VG)
- [x] JavaScript-interaktivitet
- [x] Fetch API
- [x] Responsiv layout
- [x] Formulärvalidering
- [x] Kod-struktur

### Webbserverprogrammering 1 (G/VG)
- [x] Flask routing
- [x] Databas CRUD
- [x] Autentisering
- [x] Säkerhet
- [x] Backend-logik

## 🚀 Publicering (Frivilligt)

Om ni får tillgång till NFGY webbserver:
```bash
# Exportera projektet
zip -r casino.zip casino/

# Ladda upp till server
# Följ NFGY:s instruktioner
```

## 💡 Tips

- Test olika scenarion (vinna, förlora, oavgjort)
- Testa validering (negativa belopp, för stora insatser)
- Visa säkerhetsfunktioner (hashade lösenord i databas)
- Demonstrera CRUD-operationer tydligt
- Visa responsivitet live

## 📧 Support

Vid frågor, kontrollera:
1. README.md - Full dokumentation
2. DESIGNMANUAL.md - Designbeslut
3. Koden är kommenterad
4. Terminal-output för felsökning

**Lycka till med presentationen! 🎉**
