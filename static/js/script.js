// UI Toggle Functions
function toggleAuth() {
    const loginCard = document.getElementById('loginCard');
    const registerCard = document.getElementById('registerCard');
    loginCard.classList.toggle('hidden');
    registerCard.classList.toggle('hidden');
}

function handleAuth(type) {
    // For this UI demo, any login/register works
    const email = type === 'login' ? document.getElementById('loginEmail').value : document.getElementById('regEmail').value;
    if (email) {
        document.getElementById('userDisplayName').textContent = email;
    }
    
    document.getElementById('authSection').classList.add('hidden');
    document.getElementById('appSection').classList.remove('hidden');
    document.getElementById('topNavbar').style.display = 'flex';
    loadHistory();
}

async function logout() {
    try {
        await fetch("/logout");
        window.location.reload();
    } catch (error) {
        console.error("Logout failed:", error);
        window.location.reload();
    }
}

// Error Handling
function showError(message) {
    const errDiv = document.getElementById('errorMessage');
    errDiv.textContent = message;
    errDiv.classList.remove('hidden');
    setTimeout(() => {
        errDiv.classList.add('hidden');
    }, 5000);
}

// Analysis Logic
async function analyzeNews() {
    const url = document.getElementById('newsUrl').value;
    const text = document.getElementById('newsText').value;
    const analyzeBtn = document.getElementById('analyzeBtn');
    const spinner = document.getElementById('loadingSpinner');
    const resultCard = document.getElementById('resultCard');

    if (!url && !text) {
        showError("Please provide a URL or paste some text to analyze.");
        return;
    }

    // Show loading state
    analyzeBtn.disabled = true;
    spinner.style.display = 'block';
    resultCard.style.display = 'none';

    try {
        const response = await fetch("/analyze", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ text: text, url: url })
        });

        const data = await response.json();
        console.log("Analysis Result:", data); // Debugging

        if (data.error) {
            showError(data.error); // Show actual backend error
        } else {
            displayResult(data);
            loadHistory();
        }
    } catch (error) {
        console.error("Network or parsing error:", error);
        showError("Network error: Could not reach the server.");
    } finally {
        analyzeBtn.disabled = false;
        spinner.style.display = 'none';
    }
}

function displayResult(data) {
    const resultCard = document.getElementById('resultCard');
    const badge = document.getElementById('predictionBadge');
    const mlConfidence = document.getElementById('mlConfidence');
    const finalScore = document.getElementById('finalScore');
    const sentiment = document.getElementById('sentiment');

    // Set badge
    badge.textContent = data.final_prediction;
    badge.className = `prediction-badge badge-${data.final_prediction}`;

    // Set stats
    mlConfidence.textContent = `${(data.ml_score * 100).toFixed(1)}%`;
    finalScore.textContent = data.final_score.toFixed(2);
    sentiment.textContent = data.sentiment;

    // Show card with animation
    resultCard.style.display = 'block';
    resultCard.style.animation = 'fadeIn 0.5s ease-out';
}

// History Logic
async function loadHistory() {
    const container = document.getElementById('historyContainer');
    
    try {
        const response = await fetch("/history");
        const history = await response.json();

        if (history.length === 0) {
            container.innerHTML = '<p style="text-align:center; color:var(--text-muted); padding:1rem;">No history found.</p>';
            return;
        }

        container.innerHTML = history.map(item => `
            <div class="history-item">
                <div class="history-header">
                    <span class="history-badge badge-${item.prediction}">${item.prediction}</span>
                    <span class="history-time">${formatDate(item.time)}</span>
                </div>
                <div class="history-preview">${item.text || item.url}</div>
                <div style="font-size: 0.75rem; color: var(--primary); font-weight: 600; margin-top: 0.25rem;">
                    Score: ${item.score}
                </div>
            </div>
        `).join('');
    } catch (error) {
        console.error("Failed to load history:", error);
    }
}

function formatDate(dateStr) {
    if (!dateStr) return '';
    const date = new Date(dateStr);
    return date.toLocaleDateString() + ' ' + date.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
}

// Initial state
document.addEventListener('DOMContentLoaded', () => {
    // Could check for session here
});
