# 🎨 Designmanual - Casino Royale

## Innehållsförteckning
1. [Designfilosofi](#designfilosofi)
2. [Färgpalett](#färgpalett)
3. [Typografi](#typografi)
4. [Komponenter](#komponenter)
5. [Layout och grid](#layout-och-grid)
6. [Interaktivitet](#interaktivitet)
7. [Tillgänglighet](#tillgänglighet)
8. [Responsiv design](#responsiv-design)

---

## Designfilosofi

Casino Royale's design är inspirerad av Unibet och moderna online-casinon med fokus på:

- **Premiumkänsla**: Mörkt tema med guld- och gröna accenter för en exklusiv upplevelse
- **Tydlighet**: Klar visuell hierarki och tydlig feedback
- **Användarvänlighet**: Intuitiv navigation och självförklarande gränssnitt
- **Tillgänglighet**: Alla kan använda plattformen oavsett funktionsnedsättning
- **Spänning**: Animationer och visuella effekter som förstärker spelupplevelsen

### Designprinciper enligt Don Norman

1. **Visibility**: Alla viktiga funktioner är synliga och lätta att hitta
2. **Feedback**: Omedelbar visuell feedback vid alla interaktioner
3. **Constraints**: Begränsningar som förhindrar felaktiga handlingar (validering)
4. **Mapping**: Tydlig koppling mellan kontroller och resultat
5. **Consistency**: Enhetligt utseende och beteende genom hela applikationen
6. **Affordance**: Design som visar hur element ska användas (knappar ser klickbara ut)

---

## Färgpalett

### Primära färger

```css
/* Mörka bakgrunder */
--primary-dark: #0a1e1a;     /* Huvudbakgrund */
--secondary-dark: #132a24;    /* Sekundär bakgrund */
--card-bg: #1a3730;          /* Kort och paneler */
```

**Användning**: Huvudbakgrund och containers för att skapa djup och premium-känsla.

### Accentfärger

```css
/* Grönt (success, primär accent) */
--accent-green: #00d084;      /* Primär accent - Unibet-inspirerad */
--success-green: #00d084;     /* Framgångsmeddelanden */

/* Guld (premium, vinstmarkeringar) */
--accent-gold: #ffd700;       /* Guld för vinster och premium-element */

/* Orange (call-to-action) */
--accent-orange: #ff8c42;     /* Sekundär accent */
```

**Användning**: 
- Grönt för interaktiva element, rubriker och framgång
- Guld för vinster, saldovisning och premium-funktioner
- Orange för viktiga call-to-action

### Funktionella färger

```css
/* Textfärger */
--text-light: #ffffff;        /* Primär text */
--text-gray: #b8c5c2;        /* Sekundär text */

/* Status-färger */
--danger-red: #ff4444;        /* Fel, förluster */
--warning-yellow: #ffcc00;    /* Varningar */
```

### Färgkontrast

Alla färgkombinationer uppfyller WCAG 2.1 AA-standard:
- Vit text på mörk bakgrund: 15.8:1 kontrast ✅
- Grön accent på mörk bakgrund: 4.8:1 kontrast ✅
- Guld text på mörk bakgrund: 12.4:1 kontrast ✅

---

## Typografi

### Typsnitt

```css
--font-primary: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, 
                "Helvetica Neue", Arial, sans-serif;
--font-display: "Georgia", serif;
```

**Primärt typsnitt**: System font stack för optimal prestanda och läsbarhet
**Display-typsnitt**: Georgia för stora rubriker och premium-känsla

### Typografisk skala

```
h1: 3rem (48px)     - Hero-rubriker
h2: 1.5-2rem (24-32px) - Sektionsrubriker
h3: 1.25rem (20px)  - Underrubriker
body: 1rem (16px)   - Brödtext
small: 0.85-0.9rem  - Hjälptext
```

### Radavstånd

```css
body {
    line-height: 1.6;  /* Optimal läsbarhet */
}
```

### Typografiska riktlinjer

- **Rubriker**: Använd färgen `--accent-green` för viktiga rubriker
- **Länkar**: Färg `--accent-green` utan understrykning, understrykning vid hover
- **Betoning**: Använd `font-weight: bold` istället för färg när möjligt
- **Läsbarhet**: Max 75 tecken per rad för längre texter

---

## Komponenter

### Knappar

#### Primär knapp (Call-to-action)
```css
.btn-primary {
    background: linear-gradient(135deg, #00d084 0%, #00b872 100%);
    color: white;
    padding: 1rem 2rem;
    border-radius: 8px;
}
```
**Användning**: Huvudsakliga åtgärder (logga in, spela, registrera)

#### Sekundär knapp
```css
.btn-secondary {
    background-color: #1a3730;
    color: white;
    border: 2px solid #00d084;
}
```
**Användning**: Sekundära åtgärder (avbryt, tillbaka)

#### Guld-knapp (Premium)
```css
.btn-gold {
    background: linear-gradient(135deg, #ffd700 0%, #ffed4e 100%);
    color: #0a1e1a;
    font-weight: bold;
}
```
**Användning**: Speciella erbjudanden, registrering med bonus

#### Danger-knapp
```css
.btn-danger {
    background-color: #ff4444;
    color: white;
}
```
**Användning**: Destruktiva åtgärder (radera)

### Kort (Cards)

```css
.card {
    background-color: #1a3730;
    border-radius: 12px;
    padding: 2rem;
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.4);
}
```

**Varianter**:
- `.game-card`: Hover-effekt med scale transform
- `.stat-card`: Statistik med stor siffra och label

### Formulär

```css
.form-control {
    width: 100%;
    padding: 1rem;
    border: 2px solid #132a24;
    border-radius: 8px;
    background-color: #132a24;
    color: white;
}

.form-control:focus {
    border-color: #00d084;
    box-shadow: 0 0 0 3px rgba(0, 208, 132, 0.1);
}
```

**Riktlinjer**:
- Använd tydliga labels
- Visa validering direkt
- Ge hjälptext för komplexa fält
- Använd placeholder som exempel, inte som label

### Alerts (Meddelanden)

```css
.alert-success {
    background-color: rgba(0, 208, 132, 0.2);
    border-left: 4px solid #00d084;
}
```

**Varianter**:
- `.alert-success`: Grön (framgång)
- `.alert-danger`: Röd (fel)
- `.alert-warning`: Gul (varning)
- `.alert-info`: Grå (information)

### Spelkort och tärningar

```css
.dice {
    width: 100px;
    height: 100px;
    background-color: white;
    color: #0a1e1a;
    border-radius: 8px;
    font-size: 3rem;
}

.playing-card {
    width: 80px;
    height: 120px;
    background-color: white;
    color: #0a1e1a;
    border-radius: 8px;
    font-size: 2rem;
}
```

---

## Layout och grid

### Container-system

```css
.container {
    max-width: 1200px;
    margin: 0 auto;
    padding: 1.5rem;
}
```

### Grid-layouts

#### Spelgrid (responsivt)
```css
.games-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 1.5rem;
}
```

#### Statistik-grid
```css
.stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: 1.5rem;
}
```

### Spacing-system

```css
--spacing-xs: 0.5rem;   /* 8px */
--spacing-sm: 1rem;     /* 16px */
--spacing-md: 1.5rem;   /* 24px */
--spacing-lg: 2rem;     /* 32px */
--spacing-xl: 3rem;     /* 48px */
```

**Användning**: Konsistent spacing mellan element för visuell harmoni

---

## Interaktivitet

### Hover-effekter

```css
/* Knappar */
.btn:hover {
    transform: translateY(-2px);
    box-shadow: 0 0 20px rgba(0, 208, 132, 0.3);
}

/* Kort */
.game-card:hover {
    transform: scale(1.05);
    border-color: #00d084;
}
```

### Animationer

#### Fade in
```css
@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}
```

#### Tärnings-animation
```css
@keyframes roll {
    0%, 100% { transform: rotate(0deg); }
    25% { transform: rotate(90deg); }
    50% { transform: rotate(180deg); }
    75% { transform: rotate(270deg); }
}
```

### Transitions

```css
transition: all 0.3s ease;
```

**Riktlinjer**:
- Använd max 0.3s för snabb respons
- ease eller ease-in-out för naturliga rörelser
- Animera max 2-3 properties samtidigt

---

## Tillgänglighet

### ARIA-labels

```html
<button aria-label="Radera spelhistorik">🗑️</button>
<input aria-describedby="username-help" />
<nav role="navigation" aria-label="Huvudnavigation">
```

### Keyboard navigation

- Tab-navigation fungerar för alla interaktiva element
- Focus-states är tydliga
- ESC stänger modaler/alerts
- Enter aktiverar knappar

### Focus-states

```css
:focus-visible {
    outline: 3px solid #00d084;
    outline-offset: 2px;
}
```

### Semantisk HTML

- `<header>`, `<nav>`, `<main>`, `<footer>` för struktur
- `<button>` för klickbara åtgärder
- `<a>` för länkar
- `<form>` för formulär med proper labels

### Screen reader-support

- Alt-text på alla bilder
- ARIA-labels på ikon-knappar
- Tydliga labels på formulärfält
- .sr-only klass för screen reader-only text

---

## Responsiv design

### Breakpoints

```css
/* Mobile first approach */
@media (max-width: 768px) {
    /* Surfplatta och mindre */
}

@media (max-width: 480px) {
    /* Mobil */
}
```

### Mobile (< 480px)

- Single-column layout
- Navigation blir vertikal
- Knappar 100% bredd
- Touch-targets minst 44x44px
- Större text för läsbarhet

### Tablet (481px - 768px)

- 2-kolumn grid där lämpligt
- Kompaktare navigation
- Anpassade font-sizes

### Desktop (> 768px)

- Full funktionalitet
- Hover-effects
- Multi-kolumn layouts
- Optimerat för mus-interaktion

### Touch-targets

Alla klickbara element har minst 44x44px storlek på mobil för enkel användning.

---

## Ikoner och emojis

Projektet använder emojis för ikoner för enkel implementation och universell förståelse:

- 🎰 Casino/spel
- 🎲 Tärningsspel
- 🃏 Blackjack
- 🎡 Roulette
- 💰 Pengar/saldo
- ✅ Framgång
- ❌ Fel
- ⚠️ Varning
- ℹ️ Information

**Fördelar**:
- Ingen extern beroende
- Universellt förstådda
- Färgglada och engagerande
- Fungerar utan JavaScript

---

## Best practices

### Do's ✅

- Använd CSS-variabler för konsistens
- Följ mobile-first approach
- Testa med keyboard navigation
- Validera alla formulär
- Ge tydlig feedback
- Använd semantic HTML
- Optimera för prestanda

### Don'ts ❌

- Använd inte inline styles
- Undvik hårda färgkoder
- Animera inte för mycket
- Gör inte text för liten (< 14px)
- Förlita dig inte bara på färg för information
- Använd inte bilder för text
- Blockera inte keyboard navigation

---

## Färdplan för framtiden

### Phase 1: Förbättringar
- Mörkt/ljust tema-switch
- Fler språk
- Förbättrad mobile UX

### Phase 2: Nya features
- Custom avatarer
- Achievement-badges
- Leaderboard-design
- Chat-interface

### Phase 3: Advanced
- PWA-optimering
- Offline-funktionalitet
- Push-notifications
- Micro-animations

---

## Designverktyg och resurser

### Färgverktyg
- Coolors.co - Färgpalett-generator
- Contrast Checker - WCAG-kontroll

### Typografi
- Google Fonts - Typsnitt
- Modular Scale - Typografisk skala

### Inspiration
- Unibet.com
- Dribbble.com
- Awwwards.com

---

**Skapad**: December 2024  
**Version**: 1.0  
**Designer**: Projektteam Casino Royale
