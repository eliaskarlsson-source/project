// ===== Utility functions =====
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} fade-in`;
    alertDiv.textContent = message;
    
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        setTimeout(() => {
            alertDiv.style.opacity = '0';
            setTimeout(() => alertDiv.remove(), 300);
        }, 3000);
    }
}

function formatCurrency(amount) {
    return `${amount.toFixed(2)} kr`;
}

// ===== Tärningsspel =====
class DiceGame {
    constructor() {
        this.betInput = document.getElementById('bet-amount');
        this.guessInput = document.getElementById('guess-number');
        this.playButton = document.getElementById('play-dice');
        this.resultDiv = document.getElementById('game-result');
        this.diceContainer = document.getElementById('dice-container');
        this.balanceDisplay = document.getElementById('user-balance');
        
        if (this.playButton) {
            this.playButton.addEventListener('click', () => this.play());
        }
    }
    
    async play() {
        const betAmount = parseFloat(this.betInput.value);
        const guess = parseInt(this.guessInput.value);
        
        // Validering
        if (isNaN(betAmount) || betAmount < 10 || betAmount > 500) {
            showAlert('Insatsen måste vara mellan 10 och 500 kr', 'danger');
            return;
        }
        
        if (isNaN(guess) || guess < 2 || guess > 12) {
            showAlert('Gissningen måste vara mellan 2 och 12', 'danger');
            return;
        }
        
        // Disable knappen under spel
        this.playButton.disabled = true;
        this.playButton.textContent = 'Kastar...';
        
        try {
            const response = await fetch('/api/play/dice', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    bet_amount: betAmount,
                    guess: guess
                })
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Något gick fel');
            }
            
            const data = await response.json();
            this.displayResult(data);
            
        } catch (error) {
            showAlert(error.message, 'danger');
        } finally {
            this.playButton.disabled = false;
            this.playButton.textContent = '🎲 Kasta tärningar';
        }
    }
    
    displayResult(data) {
        // Visa tärningarna med animation
        this.diceContainer.innerHTML = `
            <div class="dice">${data.dice1}</div>
            <div class="dice">${data.dice2}</div>
        `;
        
        // Visa resultat
        let resultHTML = `
            <h3>Resultat: ${data.total}</h3>
        `;
        
        if (data.result === 'win') {
            resultHTML += `
                <p class="result-win" style="font-size: 1.5rem;">🎉 PERFEKT! Du vann ${formatCurrency(data.winnings)}!</p>
            `;
        } else if (data.result === 'near_win') {
            resultHTML += `
                <p class="result-win" style="font-size: 1.3rem;">👍 Nära! Du vann ${formatCurrency(data.winnings)}!</p>
            `;
        } else {
            resultHTML += `
                <p class="result-loss" style="font-size: 1.2rem;">😔 Tyvärr! Du förlorade ${formatCurrency(Math.abs(data.winnings))}</p>
            `;
        }
        
        resultHTML += `<p>Nytt saldo: <strong>${formatCurrency(data.new_balance)}</strong></p>`;
        
        this.resultDiv.innerHTML = resultHTML;
        this.resultDiv.classList.add('fade-in');
        
        // Uppdatera saldo i navigation
        if (this.balanceDisplay) {
            this.balanceDisplay.textContent = formatCurrency(data.new_balance);
        }
    }
}

// ===== Blackjack =====
class BlackjackGame {
    constructor() {
        this.betInput = document.getElementById('bet-amount');
        this.startButton = document.getElementById('start-blackjack');
        this.hitButton = document.getElementById('hit-button');
        this.standButton = document.getElementById('stand-button');
        this.resultDiv = document.getElementById('game-result');
        this.playerCardsDiv = document.getElementById('player-cards');
        this.dealerCardsDiv = document.getElementById('dealer-cards');
        this.playerTotalDiv = document.getElementById('player-total');
        this.dealerTotalDiv = document.getElementById('dealer-total');
        this.balanceDisplay = document.getElementById('user-balance');
        this.gameStarted = false;
        
        if (this.startButton) {
            this.startButton.addEventListener('click', () => this.start());
        }
        
        if (this.hitButton) {
            this.hitButton.addEventListener('click', () => this.hit());
        }
        
        if (this.standButton) {
            this.standButton.addEventListener('click', () => this.stand());
        }
    }
    
    async start() {
        const betAmount = parseFloat(this.betInput.value);
        
        if (isNaN(betAmount) || betAmount < 20 || betAmount > 1000) {
            showAlert('Insatsen måste vara mellan 20 och 1000 kr', 'danger');
            return;
        }
        
        this.startButton.disabled = true;
        this.betInput.disabled = true;
        
        try {
            const response = await fetch('/api/play/blackjack', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    action: 'start',
                    bet_amount: betAmount
                })
            });
            
            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.error || 'Något gick fel');
            }
            
            const data = await response.json();
            this.gameStarted = true;
            this.displayCards(data);
            this.hitButton.disabled = false;
            this.standButton.disabled = false;
            this.resultDiv.innerHTML = '';
            
        } catch (error) {
            showAlert(error.message, 'danger');
            this.startButton.disabled = false;
            this.betInput.disabled = false;
        }
    }
    
    async hit() {
        if (!this.gameStarted) return;
        
        this.hitButton.disabled = true;
        
        try {
            const response = await fetch('/api/play/blackjack', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    action: 'hit'
                })
            });
            
            const data = await response.json();
            
            this.displayPlayerCards(data.player_cards, data.player_total);
            
            if (data.bust) {
                this.endGame('Du fick över 21! Dealern vinner.', 'loss', 0);
            } else {
                this.hitButton.disabled = false;
            }
            
        } catch (error) {
            showAlert(error.message, 'danger');
            this.hitButton.disabled = false;
        }
    }
    
    async stand() {
        if (!this.gameStarted) return;
        
        this.hitButton.disabled = true;
        this.standButton.disabled = true;
        
        try {
            const response = await fetch('/api/play/blackjack', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    action: 'stand'
                })
            });
            
            const data = await response.json();
            
            this.displayPlayerCards(data.player_cards, data.player_total);
            this.displayDealerCards(data.dealer_cards, data.dealer_total);
            
            let message = '';
            if (data.result === 'win') {
                message = `🎉 Du vann! +${formatCurrency(data.winnings)}`;
            } else if (data.result === 'push') {
                message = '🤝 Oavgjort! Du får tillbaka din insats.';
            } else {
                message = `😔 Dealern vann. -${formatCurrency(Math.abs(data.winnings))}`;
            }
            
            this.endGame(message, data.result, data.new_balance);
            
        } catch (error) {
            showAlert(error.message, 'danger');
        }
    }
    
    displayCards(data) {
        this.displayPlayerCards(data.player_cards, data.player_total);
        this.displayDealerCards(data.dealer_cards, data.dealer_total);
    }
    
    displayPlayerCards(cards, total) {
        this.playerCardsDiv.innerHTML = cards.map(card => 
            `<div class="playing-card">${card}</div>`
        ).join('');
        this.playerTotalDiv.textContent = `Total: ${total}`;
    }
    
    displayDealerCards(cards, total) {
        this.dealerCardsDiv.innerHTML = cards.map(card => 
            `<div class="playing-card">${card}</div>`
        ).join('');
        this.dealerTotalDiv.textContent = `Total: ${total}`;
    }
    
    endGame(message, result, newBalance) {
        this.gameStarted = false;
        this.hitButton.disabled = true;
        this.standButton.disabled = true;
        this.startButton.disabled = false;
        this.betInput.disabled = false;
        
        const resultClass = result === 'win' ? 'result-win' : 
                           result === 'push' ? 'result-push' : 'result-loss';
        
        this.resultDiv.innerHTML = `
            <h3 class="${resultClass}" style="font-size: 1.5rem;">${message}</h3>
            ${newBalance ? `<p>Nytt saldo: <strong>${formatCurrency(newBalance)}</strong></p>` : ''}
        `;
        this.resultDiv.classList.add('fade-in');
        
        if (newBalance && this.balanceDisplay) {
            this.balanceDisplay.textContent = formatCurrency(newBalance);
        }
    }
}

// ===== Form validation =====
function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return;
    
    form.addEventListener('submit', (e) => {
        const inputs = form.querySelectorAll('input[required]');
        let isValid = true;
        
        inputs.forEach(input => {
            if (!input.value.trim()) {
                isValid = false;
                input.style.borderColor = 'var(--danger-red)';
            } else {
                input.style.borderColor = 'var(--secondary-dark)';
            }
        });
        
        if (!isValid) {
            e.preventDefault();
            showAlert('Vänligen fyll i alla fält', 'danger');
        }
    });
}

// ===== Bekräfta radering =====
function confirmDelete(event, itemName) {
    if (!confirm(`Är du säker på att du vill radera ${itemName}?`)) {
        event.preventDefault();
        return false;
    }
    return true;
}

// ===== Keyboard navigation för tillgänglighet =====
document.addEventListener('keydown', (e) => {
    // ESC för att stänga modals/alerts
    if (e.key === 'Escape') {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => alert.remove());
    }
});

// ===== Auto-hide flash messages =====
document.addEventListener('DOMContentLoaded', () => {
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    });
    
    // Initiera spel baserat på sida
    const gameName = document.body.dataset.game;
    
    if (gameName === 'Tärningsspel') {
        new DiceGame();
    } else if (gameName === 'Blackjack') {
        new BlackjackGame();
    }
    
    // Form validering
    validateForm('register-form');
    validateForm('login-form');
    
    // Smooth scroll för interna länkar
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
});

// ===== Service Worker för PWA (optional) =====
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        // Uncomment när du vill ha PWA-funktionalitet
        // navigator.serviceWorker.register('/static/sw.js');
    });
}
