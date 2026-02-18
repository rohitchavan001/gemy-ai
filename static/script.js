let systemInfoVisible = true;

// Load chat history on page load
window.addEventListener('DOMContentLoaded', () => {
    loadHistory();
    updateSystemInfo();
    setInterval(updateSystemInfo, 30000); // Update every 30 seconds
});

function handleKeyPress(event) {
    if (event.key === 'Enter') {
        sendMessage();
    }
}

function sendQuickMessage(message) {
    document.getElementById('messageInput').value = message;
    sendMessage();
}

async function sendMessage() {
    const input = document.getElementById('messageInput');
    const message = input.value.trim();
    
    if (!message) return;
    
    // Clear input
    input.value = '';
    
    // Add user message to chat
    addMessage('user', message);
    
    // Show loading
    const loadingId = addLoadingMessage();
    
    try {
        const response = await fetch('/api/chat', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ message })
        });
        
        const data = await response.json();
        
        // Remove loading
        removeLoadingMessage(loadingId);
        
        if (data.success) {
            addMessage('assistant', data.response);
        } else {
            addMessage('assistant', '❌ Error: ' + data.error);
        }
    } catch (error) {
        removeLoadingMessage(loadingId);
        addMessage('assistant', '❌ Connection error: ' + error.message);
    }
}

function addMessage(role, content) {
    const container = document.getElementById('chatContainer');
    
    // Remove welcome message if exists
    const welcome = container.querySelector('.welcome-message');
    if (welcome) welcome.remove();
    
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}-message`;
    
    const label = document.createElement('div');
    label.className = 'message-label';
    label.textContent = role === 'user' ? 'You' : '🤖 Gemy';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.textContent = content;
    
    messageDiv.appendChild(label);
    messageDiv.appendChild(contentDiv);
    container.appendChild(messageDiv);
    
    // Scroll to bottom
    container.scrollTop = container.scrollHeight;
}

function addLoadingMessage() {
    const container = document.getElementById('chatContainer');
    const loadingDiv = document.createElement('div');
    loadingDiv.className = 'message assistant-message';
    loadingDiv.id = 'loading-' + Date.now();
    
    const label = document.createElement('div');
    label.className = 'message-label';
    label.textContent = '🤖 Gemy';
    
    const contentDiv = document.createElement('div');
    contentDiv.className = 'message-content';
    contentDiv.innerHTML = '<div class="loading"></div>';
    
    loadingDiv.appendChild(label);
    loadingDiv.appendChild(contentDiv);
    container.appendChild(loadingDiv);
    
    container.scrollTop = container.scrollHeight;
    
    return loadingDiv.id;
}

function removeLoadingMessage(id) {
    const loading = document.getElementById(id);
    if (loading) loading.remove();
}

async function loadHistory() {
    try {
        const response = await fetch('/api/history');
        const data = await response.json();
        
        if (data.success && data.history.length > 0) {
            const container = document.getElementById('chatContainer');
            const welcome = container.querySelector('.welcome-message');
            if (welcome) welcome.remove();
            
            data.history.forEach(msg => {
                addMessage(msg.role, msg.content);
            });
        }
    } catch (error) {
        console.error('Failed to load history:', error);
    }
}

async function clearChat() {
    if (!confirm('Clear all chat history?')) return;
    
    try {
        const response = await fetch('/api/clear', { method: 'POST' });
        const data = await response.json();
        
        if (data.success) {
            const container = document.getElementById('chatContainer');
            container.innerHTML = `
                <div class="welcome-message">
                    <p>Chat history cleared!</p>
                </div>
            `;
        }
    } catch (error) {
        alert('Failed to clear history: ' + error.message);
    }
}

async function updateSystemInfo() {
    if (!systemInfoVisible) return;
    
    try {
        const response = await fetch('/api/system');
        const data = await response.json();
        
        if (data.success) {
            document.getElementById('batteryInfo').textContent = '🔋 ' + data.battery;
            document.getElementById('cpuInfo').textContent = '💻 ' + data.cpu;
            document.getElementById('memoryInfo').textContent = '🧠 ' + data.memory;
        }
    } catch (error) {
        console.error('Failed to update system info:', error);
    }
}

function toggleSystemInfo() {
    const systemBar = document.getElementById('systemBar');
    systemInfoVisible = !systemInfoVisible;
    systemBar.style.display = systemInfoVisible ? 'flex' : 'none';
}

function showHelp() {
    sendQuickMessage('/help');
}
