// ARGUS Research Intelligence - Frontend Logic

const chatMessages = document.getElementById('chatMessages');
const userInput = document.getElementById('userInput');
const sendBtn = document.getElementById('sendBtn');
const loadingOverlay = document.getElementById('loadingOverlay');
const progressBar = document.getElementById('progressBar');
const loadingStatus = document.getElementById('loadingStatus');

let currentGoalId = null;
let isProcessing = false;

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    userInput.focus();
});

// Event Listeners
sendBtn.addEventListener('click', sendMessage);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !isProcessing) {
        sendMessage();
    }
});

// Send Message
async function sendMessage() {
    const message = userInput.value.trim();
    if (!message || isProcessing) return;

    isProcessing = true;
    userInput.value = '';

    // Add user message
    addMessage(message, 'user');

    // Show loading
    showLoading();

    try {
        // Determine if this is a follow-up or new research
        let response;
        if (currentGoalId) {
            response = await sendFollowUp(message);
        } else {
            response = await startResearch(message);
        }

        // Add system response
        addSystemResponse(response);

    } catch (error) {
        addErrorMessage(error.message);
    } finally {
        hideLoading();
        isProcessing = false;
        userInput.focus();
    }
}

// Start New Research
async function startResearch(title) {
    updateLoadingStatus('Initializing research engine...', 10);

    const response = await fetch('/api/research', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            title: title,
            description: title,
        })
    });

    updateLoadingStatus('Collecting evidence...', 50);

    if (!response.ok) {
        throw new Error('Research failed');
    }

    const data = await response.json();
    currentGoalId = data.goal_id;
    
    updateLoadingStatus('Generating report...', 90);
    
    return data;
}

// Send Follow-up
async function sendFollowUp(instruction) {
    updateLoadingStatus('Processing follow-up analysis...', 30);

    const response = await fetch('/api/followup', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
            goal_id: currentGoalId,
            instruction: instruction
        })
    });

    updateLoadingStatus('Analyzing...', 70);

    if (!response.ok) {
        throw new Error('Follow-up analysis failed');
    }

    return await response.json();
}

// Add Message to Chat
function addMessage(content, type) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}`;
    
    const time = new Date().toLocaleTimeString('ko-KR', { hour: '2-digit', minute: '2-digit' });
    
    messageDiv.innerHTML = `
        <div class="message-content">
            <div class="message-header">
                <span class="message-sender">${type === 'user' ? 'USER' : 'ARGUS'}</span>
                <span class="message-time">${time}</span>
            </div>
            <div class="message-body">
                <p>${escapeHtml(content)}</p>
            </div>
        </div>
    `;
    
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

// Add System Response
function addSystemResponse(data) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message system';
    
    const time = new Date().toLocaleTimeString('ko-KR', { hour: '2-digit', minute: '2-digit' });
    
    let reportHtml = '';
    
    if (data.status === 'clarifying') {
        reportHtml = `
            <p>Goal requires clarification:</p>
            <ul>
                ${data.questions.map(q => `<li>${escapeHtml(q)}</li>`).join('')}
            </ul>
        `;
    } else if (data.report) {
        const report = data.report;
        const confidencePercent = Math.round(report.confidence_score * 100);
        
        reportHtml = `
            <div class="report">
                <div class="report-title">RESEARCH REPORT</div>
                
                <div class="report-section">
                    <div class="report-label">TITLE</div>
                    <div class="report-value">${escapeHtml(report.title)}</div>
                </div>
                
                <div class="report-section">
                    <div class="report-label">SUMMARY</div>
                    <div class="report-value">${escapeHtml(report.summary)}</div>
                </div>
                
                <div class="report-section">
                    <div class="report-label">CONCLUSION</div>
                    <div class="report-value">${escapeHtml(report.conclusion)}</div>
                </div>
                
                <div class="report-section">
                    <div class="report-label">CONFIDENCE LEVEL</div>
                    <div class="report-value">${confidencePercent}% - ${report.confidence_score >= 0.7 ? 'HIGH' : report.confidence_score >= 0.5 ? 'MEDIUM' : 'LOW'}</div>
                    <div class="confidence-bar">
                        <div class="confidence-fill" style="width: ${confidencePercent}%"></div>
                    </div>
                </div>
                
                ${report.evidence_list && report.evidence_list.length > 0 ? `
                    <div class="report-section">
                        <div class="report-label">EVIDENCE COLLECTED (${report.evidence_list.length})</div>
                        <ul class="evidence-list">
                            ${report.evidence_list.slice(0, 5).map(ev => `
                                <li class="evidence-item">
                                    <span class="evidence-source">${ev.source?.type || 'unknown'}</span>
                                    <br>${escapeHtml((ev.content || '').substring(0, 150))}...
                                </li>
                            `).join('')}
                        </ul>
                    </div>
                ` : ''}
            </div>
            
            <p>Goal ID: <code>${data.goal_id}</code></p>
            <p>Enter a follow-up question for additional analysis.</p>
        `;
    } else {
        reportHtml = `<p>${JSON.stringify(data, null, 2)}</p>`;
    }
    
    messageDiv.innerHTML = `
        <div class="message-content">
            <div class="message-header">
                <span class="message-sender">ARGUS</span>
                <span class="message-time">${time}</span>
            </div>
            <div class="message-body">
                ${reportHtml}
            </div>
        </div>
    `;
    
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

// Add Error Message
function addErrorMessage(error) {
    const messageDiv = document.createElement('div');
    messageDiv.className = 'message system';
    
    messageDiv.innerHTML = `
        <div class="message-content" style="border-color: var(--accent-secondary);">
            <div class="message-header">
                <span class="message-sender" style="color: var(--accent-secondary);">ERROR</span>
                <span class="message-time">SYSTEM</span>
            </div>
            <div class="message-body">
                <p style="color: var(--accent-secondary);">${escapeHtml(error)}</p>
                <p>Please try again or enter a new topic.</p>
            </div>
        </div>
    `;
    
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

// Show/Hide Loading
function showLoading() {
    loadingOverlay.classList.add('active');
    progressBar.style.width = '0%';
    updateLoadingStatus('Initializing...', 0);
}

function hideLoading() {
    loadingOverlay.classList.remove('active');
}

function updateLoadingStatus(status, progress) {
    loadingStatus.textContent = status;
    progressBar.style.width = `${progress}%`;
}

// Scroll to Bottom
function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
