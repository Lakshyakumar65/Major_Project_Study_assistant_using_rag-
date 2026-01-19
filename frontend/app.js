const API_URL = "http://localhost:8000";

const chatContainer = document.getElementById('chat-container');
const userInput = document.getElementById('user-input');
const sendBtn = document.getElementById('send-btn');
const fileInput = document.getElementById('file-input');
const dropArea = document.getElementById('drop-area');
const uploadStatus = document.getElementById('upload-status');

// Chat Logic
async function sendMessage() {
    const question = userInput.value.trim();
    if (!question) return;

    // Add user message
    addMessage(question, 'user');
    userInput.value = '';
    userInput.disabled = true;
    sendBtn.disabled = true;

    // Add loading indicator
    const loadingId = addLoadingMessage();

    try {
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({ question }),
        });

        if (!response.ok) {
            throw new Error(`Server error: ${response.status}`);
        }

        const data = await response.json();

        // Remove loading indicator
        removeMessage(loadingId);

        // Add bot response
        addMessage(data.answer, 'bot', data.sources);

    } catch (error) {
        console.error('Error:', error);
        removeMessage(loadingId);

        let errorMsg = "Sorry, I encountered an error. ";

        if (error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
            errorMsg += "Cannot connect to the backend server. Please make sure it's running on http://localhost:8000";
        } else if (error.message.includes('500')) {
            errorMsg += "The server encountered an error processing your request.";
        } else {
            errorMsg += error.message;
        }

        addMessage(errorMsg, 'bot', [], true);
    } finally {
        userInput.disabled = false;
        sendBtn.disabled = false;
        userInput.focus();
    }
}

function addMessage(text, type, sources = [], isError = false) {
    const msgDiv = document.createElement('div');
    msgDiv.className = `message ${type}`;
    if (isError) msgDiv.classList.add('error');

    let contentHtml = `<div class="message-content">${formatText(text)}</div>`;

    if (sources && sources.length > 0) {
        const uniqueSources = [...new Set(sources.map(s => s.source))];
        const sourcesHtml = uniqueSources.map(s => {
            // Extract just the filename if it's a path
            const filename = s.split('/').pop().split('\\').pop();
            return `<span class="source-tag" title="${s}">📄 ${filename}</span>`;
        }).join('');
        contentHtml += `<div class="sources"><strong>Sources:</strong> ${sourcesHtml}</div>`;
    }

    msgDiv.innerHTML = contentHtml;
    chatContainer.appendChild(msgDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;

    const id = 'msg-' + Date.now();
    msgDiv.id = id;
    return id;
}

function addLoadingMessage() {
    const msgDiv = document.createElement('div');
    msgDiv.className = 'message bot loading';
    msgDiv.innerHTML = `<div class="message-content"><span class="loading-dots">Thinking</span></div>`;
    chatContainer.appendChild(msgDiv);
    chatContainer.scrollTop = chatContainer.scrollHeight;

    const id = 'loading-' + Date.now();
    msgDiv.id = id;
    return id;
}

function removeMessage(id) {
    const el = document.getElementById(id);
    if (el) el.remove();
}

function formatText(text) {
    // Simple formatting for newlines
    return text.replace(/\n/g, '<br>');
}

// Event Listeners
sendBtn.addEventListener('click', sendMessage);
userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') sendMessage();
});

// File Upload Logic
dropArea.addEventListener('click', () => fileInput.click());

dropArea.addEventListener('dragover', (e) => {
    e.preventDefault();
    dropArea.style.borderColor = 'var(--accent)';
    dropArea.style.backgroundColor = 'rgba(59, 130, 246, 0.05)';
});

dropArea.addEventListener('dragleave', () => {
    dropArea.style.borderColor = 'var(--border-color)';
    dropArea.style.backgroundColor = 'transparent';
});

dropArea.addEventListener('drop', (e) => {
    e.preventDefault();
    dropArea.style.borderColor = 'var(--border-color)';
    dropArea.style.backgroundColor = 'transparent';

    if (e.dataTransfer.files.length) {
        handleFileUpload(e.dataTransfer.files[0]);
    }
});

fileInput.addEventListener('change', () => {
    if (fileInput.files.length) {
        handleFileUpload(fileInput.files[0]);
    }
});

async function handleFileUpload(file) {
    if (!file.name.endsWith('.txt')) {
        uploadStatus.innerHTML = '<span style="color: #ef4444;">❌ Only .txt files allowed</span>';
        setTimeout(() => uploadStatus.innerHTML = '', 3000);
        return;
    }

    const formData = new FormData();
    formData.append('file', file);

    uploadStatus.innerHTML = '<span style="color: var(--accent);">⏳ Uploading and indexing...</span>';

    try {
        const response = await fetch(`${API_URL}/upload`, {
            method: 'POST',
            body: formData,
        });

        const data = await response.json();

        if (response.ok) {
            uploadStatus.innerHTML = `<span style="color: #22c55e;">✅ ${data.message}</span>`;
            // Add system message to chat
            addMessage(`📚 Uploaded "${file.name}" successfully! You can now ask questions about it.`, 'system');
            setTimeout(() => uploadStatus.innerHTML = '', 5000);
        } else {
            uploadStatus.innerHTML = `<span style="color: #ef4444;">❌ ${data.detail || 'Upload failed'}</span>`;
            setTimeout(() => uploadStatus.innerHTML = '', 5000);
        }
    } catch (error) {
        console.error('Error:', error);
        let errorMsg = 'Error uploading file';

        if (error.message.includes('Failed to fetch')) {
            errorMsg = 'Cannot connect to server';
        }

        uploadStatus.innerHTML = `<span style="color: #ef4444;">❌ ${errorMsg}</span>`;
        setTimeout(() => uploadStatus.innerHTML = '', 5000);
    }

    // Reset file input
    fileInput.value = '';
}
