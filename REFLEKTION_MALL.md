# Individuell Reflektion - Casino Royale Projekt

**Namn**: [Ditt namn]  
**Datum**: December 2024  
**Projekt**: Casino Royale - Online Mikro-Casino

---

## 1. Designbeslut kopplade till Normans principer

### Visibility (Synlighet)
*Hur gjorde jag viktiga funktioner synliga och lätta att hitta?*

**Exempel från projektet:**
- Navigation med tydliga knappar för "Logga in", "Registrera", "Dashboard"
- Saldot visas alltid i header med guldfärg för att synas tydligt
- Spelkorten har stora ikoner (🎲, 🃏) som direkt visar vad de gör
- Call-to-action knappar är stora med kontrasterande färger

**Reflektion:**
[Skriv hur du tänkte kring visibility och hur det påverkat användarupplevelsen]

---

### Feedback
*Hur gav jag användaren direkt feedback på deras handlingar?*

**Exempel från projektet:**
- Flash-meddelanden vid lyckad/misslyckad inloggning
- Omedelbar uppdatering av saldo efter varje spel
- Visuell feedback vid vinst/förlust (grönt/rött, emojis)
- Hover-effekter på knappar (transform, shadow)
- Loading-states på knappar ("Kastar...")

**Reflektion:**
[Beskriv hur feedback förbättrar användarupplevelsen och ge konkreta exempel]

---

### Constraints (Begränsningar)
*Hur förhindrade jag användaren från att göra fel?*

**Exempel från projektet:**
- Input-validering: Min/max-värden på insatser
- Disabled-states på knappar när de inte kan användas
- Formulärvalidering både client-side och server-side
- SQL-injection skydd genom parameteriserade queries
- Session-kontroll för att skydda routes

**Reflektion:**
[Diskutera hur constraints hjälper användaren och förbättrar säkerheten]

---

### Mapping
*Hur skapade jag tydlig koppling mellan kontroller och resultat?*

**Exempel från projektet:**
- "Kasta tärningar"-knapp → Tärningar visas direkt under
- "Dra kort"-knapp → Kort läggs till i spelarens hand
- Delete-knapp (🗑️) → Bekräftelsedialog → Post försvinner
- Bet-slider → Direkt visuell feedback på belopp

**Reflektion:**
[Förklara hur mapping gjorde systemet intuitivt att använda]

---

### Consistency (Konsekvens)
*Hur höll jag designen konsekvent genom hela applikationen?*

**Exempel från projektet:**
- CSS-variabler för färger, spacing, border-radius
- Återanvända komponenter (.card, .btn, .alert)
- Samma layout-struktur på alla sidor
- Enhetliga ikoner (emojis) genom hela appen
- Konsekvent typografi och spacing-system

**Reflektion:**
[Beskriv värdet av konsekvens och hur du implementerade det]

---

### Affordance
*Hur visade jag hur element skulle användas?*

**Exempel från projektet:**
- Knappar ser klickbara ut (skuggor, hover-effekter)
- Input-fält har tydliga borders och labels
- Länkar har annan styling än vanlig text
- Interaktiva kort skalar upp vid hover
- Disabled-elements ser grå ut och är inte klickbara

**Reflektion:**
[Diskutera hur affordance hjälper användare att förstå gränssnittet]

---

## 2. Tekniska utmaningar och lösningar

### Utmaning 1: [Titel på utmaning]
**Problem:**
[Beskriv den tekniska utmaningen du stötte på]

**Exempel:**
- Real-time uppdatering av saldo
- Blackjack-logik med sessions
- Responsiv design för mobil
- Form-validering både frontend och backend

**Lösning:**
[Hur löste du problemet? Vilka verktyg/tekniker använde du?]

**Lärdomar:**
[Vad lärde du dig från denna utmaning?]

---

### Utmaning 2: [Titel på utmaning]
**Problem:**
[Nästa tekniska utmaning]

**Lösning:**
[Din lösning]

**Lärdomar:**
[Vad du lärde dig]

---

### Utmaning 3: [Titel på utmaning]
**Problem:**
[Tredje utmaningen]

**Lösning:**
[Din lösning]

**Lärdomar:**
[Vad du lärde dig]

---

## 3. Integration av tre kurser

### Gränssnittsdesign
**Vad applicerade jag:**
- Användarcentrerad design med fokus på enkelhet
- Färgteori: Mörkt tema med gröna/guld accenter
- Visuell hierarki med typografi och spacing
- Responsiv design för olika enheter
- Tillgänglighet (ARIA, keyboard navigation)

**Hur bidrog det till projektet:**
[Förklara hur designkunskaper förbättrade slutresultatet]

---

### Webbutveckling 2
**Vad applicerade jag:**
- JavaScript ES6+ (async/await, klasser)
- Fetch API för kommunikation med backend
- DOM-manipulation och event-hantering
- CSS Grid och Flexbox
- Animationer och transitions

**Hur bidrog det till projektet:**
[Beskriv hur frontend-kunskaper gjorde appen interaktiv]

---

### Webbserverprogrammering 1
**Vad applicerade jag:**
- Flask routing och templates
- SQLite databas med CRUD-operationer
- Autentisering med hashade lösenord
- Sessions och cookies
- Säkerhet (SQL-injection skydd, validering)

**Hur bidrog det till projektet:**
[Förklara backend:ens roll i applikationen]

---

## 4. Lärdomar och förbättringsområden

### Vad gick bra?
[Lista 3-5 saker som fungerade riktigt bra i projektet]

1. **Exempel:** Design-systemet med CSS-variabler gjorde det lätt att hålla konsekvens
2. 
3. 
4. 

---

### Vad skulle jag göra annorlunda?
[Lista 3-5 förbättringsområden]

1. **Exempel:** Bättre planering av databasstrukturen från start
2. 
3. 
4. 

---

### Nästa steg för utveckling
[Vad skulle du vilja lägga till eller förbättra?]

**Funktionellt:**
- Fler spel (Roulette, Poker)
- Leaderboard
- Chat-funktion
- Achievements

**Tekniskt:**
- Bättre felhantering
- Enhetstester
- API-dokumentation
- Performance-optimering

**Design:**
- Mörkt/ljust tema-switch
- Animationer med mer detalj
- Förbättrad mobile UX
- Accessibility audit

---

## 5. Personlig utveckling

### Tekniska färdigheter jag utvecklat
[Vilka nya färdigheter lärde du dig?]

- 
- 
- 

### Mjuka färdigheter
[Problem-solving, planering, självständigt arbete, etc.]

- 
- 
- 

---

## 6. Sammanfattning

[Skriv en kort sammanfattning (150-200 ord) om hela projektet]

Detta projekt har...

[Avsluta med vad du är mest stolt över och vad du tar med dig till nästa projekt]

---

**Totalt antal ord**: [Räkna ord - mål: 1-2 sidor, ca 500-1000 ord]

**Datum för inlämning**: 15 december 2024
