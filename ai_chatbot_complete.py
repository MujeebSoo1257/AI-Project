# ai_chatbot_complete.py - Complete AI Chatbot in Single File
from flask import Flask, request, render_template_string, jsonify, send_file
import google.generativeai as genai
import os
import uuid
import base64
import socket
from datetime import datetime
from PIL import Image
import io
import mimetypes

app = Flask(__name__)
app.secret_key = 'your-secret-key-2024'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB

# ==================== CONFIGURATION ====================
# Get your FREE API key from: https://makersuite.google.com/app/apikey
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY_HERE"  # Replace with your actual key

# Create upload folder
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Initialize AI
ai_available = False
if GEMINI_API_KEY != "YOUR_GEMINI_API_KEY_HERE":
    try:
        genai.configure(api_key=GEMINI_API_KEY)
        text_model = genai.GenerativeModel('gemini-pro')
        vision_model = genai.GenerativeModel('gemini-pro-vision')
        ai_available = True
        print("✅ Gemini AI initialized successfully!")
    except Exception as e:
        print(f"⚠️ AI Error: {e}")
else:
    print("⚠️ Demo Mode: Add your Gemini API key for real AI!")

# Store chat sessions (in production use database)
chat_sessions = {}

# ==================== COMPLETE HTML/CSS/JS ====================
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🤖 AI Chatbot - Complete Assistant</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            height: 100vh;
            overflow: hidden;
        }

        /* Main Container */
        .app {
            display: flex;
            height: 100vh;
            background: rgba(0,0,0,0.1);
        }

        /* Sidebar */
        .sidebar {
            width: 300px;
            background: rgba(26, 26, 46, 0.95);
            backdrop-filter: blur(10px);
            color: white;
            display: flex;
            flex-direction: column;
            border-right: 1px solid rgba(255,255,255,0.1);
            transition: transform 0.3s ease;
        }

        .sidebar-header {
            padding: 20px;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }

        .logo {
            font-size: 1.5em;
            font-weight: bold;
            margin-bottom: 20px;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .logo i {
            font-size: 1.8em;
        }

        .new-chat-btn {
            width: 100%;
            padding: 12px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            border-radius: 10px;
            cursor: pointer;
            font-size: 14px;
            font-weight: bold;
            transition: all 0.3s;
        }

        .new-chat-btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(102,126,234,0.4);
        }

        .chat-list {
            flex: 1;
            overflow-y: auto;
            padding: 15px;
        }

        .chat-item {
            padding: 12px;
            margin-bottom: 8px;
            border-radius: 10px;
            cursor: pointer;
            transition: all 0.3s;
            background: rgba(255,255,255,0.05);
        }

        .chat-item:hover {
            background: rgba(102,126,234,0.3);
        }

        .chat-item.active {
            background: linear-gradient(135deg, #667eea, #764ba2);
        }

        .chat-title {
            font-size: 0.9em;
            font-weight: 500;
            margin-bottom: 5px;
        }

        .chat-date {
            font-size: 0.7em;
            opacity: 0.7;
        }

        /* Main Chat Area */
        .main-chat {
            flex: 1;
            display: flex;
            flex-direction: column;
            background: rgba(15, 15, 26, 0.95);
            backdrop-filter: blur(10px);
        }

        .chat-header {
            padding: 20px 30px;
            background: rgba(26, 26, 46, 0.9);
            border-bottom: 1px solid rgba(255,255,255,0.1);
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .chat-header h1 {
            color: white;
            font-size: 1.3em;
        }

        .model-badge {
            background: rgba(102,126,234,0.3);
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.8em;
            color: #667eea;
        }

        /* Messages Area */
        .messages {
            flex: 1;
            overflow-y: auto;
            padding: 20px;
        }

        .message {
            display: flex;
            margin-bottom: 20px;
            animation: slideIn 0.3s ease;
        }

        @keyframes slideIn {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .message.user {
            justify-content: flex-end;
        }

        .message-content {
            max-width: 70%;
            padding: 12px 18px;
            border-radius: 18px;
            position: relative;
        }

        .message.user .message-content {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
        }

        .message.assistant .message-content {
            background: rgba(45, 45, 78, 0.9);
            color: white;
        }

        .message-time {
            font-size: 0.7em;
            opacity: 0.6;
            margin-top: 5px;
        }

        /* Image & File Styles */
        .message-image {
            max-width: 250px;
            max-height: 250px;
            border-radius: 10px;
            margin-top: 10px;
            cursor: pointer;
            transition: transform 0.2s;
        }

        .message-image:hover {
            transform: scale(1.02);
        }

        .message-file {
            display: inline-flex;
            align-items: center;
            gap: 8px;
            padding: 8px 12px;
            background: rgba(255,255,255,0.1);
            border-radius: 8px;
            margin-top: 10px;
            cursor: pointer;
            transition: background 0.3s;
        }

        .message-file:hover {
            background: rgba(255,255,255,0.2);
        }

        /* Typing Indicator */
        .typing-indicator {
            display: inline-flex;
            align-items: center;
            gap: 4px;
            padding: 12px 18px;
            background: rgba(45, 45, 78, 0.9);
            border-radius: 18px;
            margin-bottom: 20px;
        }

        .typing-dot {
            width: 8px;
            height: 8px;
            background: white;
            border-radius: 50%;
            animation: typing 1.4s infinite;
        }

        .typing-dot:nth-child(2) { animation-delay: 0.2s; }
        .typing-dot:nth-child(3) { animation-delay: 0.4s; }

        @keyframes typing {
            0%, 60%, 100% { transform: translateY(0); opacity: 0.5; }
            30% { transform: translateY(-10px); opacity: 1; }
        }

        /* Input Area */
        .input-area {
            padding: 20px;
            background: rgba(26, 26, 46, 0.9);
            border-top: 1px solid rgba(255,255,255,0.1);
        }

        .input-wrapper {
            display: flex;
            gap: 10px;
            align-items: flex-end;
        }

        .action-buttons {
            display: flex;
            gap: 8px;
        }

        .action-btn {
            background: rgba(45, 45, 78, 0.9);
            border: none;
            color: white;
            width: 40px;
            height: 40px;
            border-radius: 10px;
            cursor: pointer;
            font-size: 1.2em;
            transition: all 0.3s;
        }

        .action-btn:hover {
            background: #667eea;
            transform: scale(1.05);
        }

        textarea {
            flex: 1;
            background: rgba(45, 45, 78, 0.9);
            color: white;
            border: none;
            padding: 12px;
            border-radius: 10px;
            resize: none;
            font-family: inherit;
            font-size: 14px;
            max-height: 100px;
        }

        textarea:focus {
            outline: none;
            background: rgba(55, 55, 88, 0.9);
        }

        .send-btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border: none;
            width: 50px;
            height: 40px;
            border-radius: 10px;
            cursor: pointer;
            font-size: 1.2em;
            transition: all 0.3s;
        }

        .send-btn:hover {
            transform: scale(1.05);
            box-shadow: 0 5px 20px rgba(102,126,234,0.4);
        }

        /* Modal for image preview */
        .modal {
            display: none;
            position: fixed;
            z-index: 1000;
            left: 0;
            top: 0;
            width: 100%;
            height: 100%;
            background: rgba(0,0,0,0.95);
        }

        .modal-content {
            margin: auto;
            display: block;
            max-width: 90%;
            max-height: 90%;
            margin-top: 5%;
        }

        .close {
            position: absolute;
            top: 20px;
            right: 40px;
            color: white;
            font-size: 40px;
            cursor: pointer;
        }

        /* Welcome Message */
        .welcome {
            text-align: center;
            padding: 50px;
            color: white;
        }

        .welcome i {
            font-size: 4em;
            margin-bottom: 20px;
            color: #667eea;
        }

        .features {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 20px;
            margin-top: 40px;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }

        .feature {
            padding: 15px;
            background: rgba(45, 45, 78, 0.5);
            border-radius: 10px;
            text-align: center;
        }

        /* Scrollbar */
        ::-webkit-scrollbar {
            width: 6px;
        }

        ::-webkit-scrollbar-track {
            background: rgba(255,255,255,0.1);
        }

        ::-webkit-scrollbar-thumb {
            background: #667eea;
            border-radius: 3px;
        }

        /* Mobile Responsive */
        @media (max-width: 768px) {
            .sidebar {
                position: fixed;
                transform: translateX(-100%);
                z-index: 100;
                height: 100vh;
            }
            .sidebar.open {
                transform: translateX(0);
            }
            .message-content {
                max-width: 85%;
            }
            .features {
                grid-template-columns: repeat(2, 1fr);
            }
        }

        /* Status Badge */
        .status-badge {
            display: inline-block;
            width: 8px;
            height: 8px;
            border-radius: 50%;
            margin-right: 5px;
        }
        .status-online { background: #28a745; box-shadow: 0 0 5px #28a745; }
        .status-offline { background: #dc3545; }
    </style>
</head>
<body>
    <div class="app">
        <!-- Sidebar -->
        <div class="sidebar" id="sidebar">
            <div class="sidebar-header">
                <div class="logo">
                    <i>🤖</i>
                    <span>AI Chatbot</span>
                </div>
                <button class="new-chat-btn" onclick="createNewChat()">
                    ✨ New Chat
                </button>
            </div>
            <div class="chat-list" id="chatList">
                <!-- Chat history will be loaded here -->
            </div>
        </div>

        <!-- Main Chat Area -->
        <div class="main-chat">
            <div class="chat-header">
                <button onclick="toggleSidebar()" style="background:none;border:none;color:white;font-size:1.5em;display:none;" id="menuBtn">☰</button>
                <h1>💬 AI Assistant</h1>
                <div class="model-badge">
                    <span class="status-badge {{ 'status-online' if ai_available else 'status-offline' }}"></span>
                    {{ "Gemini AI" if ai_available else "Demo Mode" }}
                </div>
            </div>

            <div class="messages" id="messages">
                <div class="welcome">
                    <i>🤖</i>
                    <h2>Welcome to AI Chatbot!</h2>
                    <p>Ask me anything, upload images, or share files</p>
                    <div class="features">
                        <div class="feature">💬 Natural Conversation</div>
                        <div class="feature">🖼️ Image Analysis</div>
                        <div class="feature">📎 File Sharing</div>
                        <div class="feature">💾 Chat History</div>
                    </div>
                </div>
            </div>

            <div class="input-area">
                <div class="input-wrapper">
                    <div class="action-buttons">
                        <input type="file" id="imageInput" accept="image/*" style="display:none" onchange="uploadImage(this)">
                        <button class="action-btn" onclick="document.getElementById('imageInput').click()">🖼️</button>
                        
                        <input type="file" id="fileInput" style="display:none" onchange="uploadFile(this)">
                        <button class="action-btn" onclick="document.getElementById('fileInput').click()">📎</button>
                    </div>
                    <textarea id="messageInput" placeholder="Type your message here..." rows="1"></textarea>
                    <button class="send-btn" onclick="sendMessage()">➤</button>
                </div>
            </div>
        </div>
    </div>

    <!-- Image Modal -->
    <div id="imageModal" class="modal">
        <span class="close" onclick="closeModal()">&times;</span>
        <img class="modal-content" id="modalImage">
    </div>

    <script>
        let currentSessionId = localStorage.getItem('sessionId') || Date.now().toString();
        let currentMessages = [];
        let isTyping = false;
        let chats = JSON.parse(localStorage.getItem('chats') || '{}');

        // Load chats on start
        function loadChats() {
            if (!chats[currentSessionId]) {
                chats[currentSessionId] = {
                    id: currentSessionId,
                    title: 'New Chat',
                    messages: [],
                    timestamp: Date.now()
                };
            }
            renderChatList();
            loadMessages();
        }

        // Render chat list
        function renderChatList() {
            const container = document.getElementById('chatList');
            const sorted = Object.values(chats).sort((a,b) => b.timestamp - a.timestamp);
            
            container.innerHTML = sorted.map(chat => `
                <div class="chat-item ${chat.id === currentSessionId ? 'active' : ''}" onclick="switchChat('${chat.id}')">
                    <div class="chat-title">${escapeHtml(chat.title)}</div>
                    <div class="chat-date">${formatDate(chat.timestamp)}</div>
                </div>
            `).join('');
        }

        // Switch chat
        function switchChat(chatId) {
            currentSessionId = chatId;
            localStorage.setItem('sessionId', chatId);
            if (!chats[chatId]) {
                chats[chatId] = {
                    id: chatId,
                    title: 'New Chat',
                    messages: [],
                    timestamp: Date.now()
                };
            }
            loadMessages();
            renderChatList();
        }

        // Create new chat
        function createNewChat() {
            currentSessionId = Date.now().toString();
            localStorage.setItem('sessionId', currentSessionId);
            chats[currentSessionId] = {
                id: currentSessionId,
                title: 'New Chat',
                messages: [],
                timestamp: Date.now()
            };
            loadMessages();
            renderChatList();
        }

        // Load messages
        function loadMessages() {
            currentMessages = chats[currentSessionId].messages;
            renderMessages();
        }

        // Render messages
        function renderMessages() {
            const container = document.getElementById('messages');
            
            if (!currentMessages || currentMessages.length === 0) {
                container.innerHTML = `
                    <div class="welcome">
                        <i>🤖</i>
                        <h2>Welcome to AI Chatbot!</h2>
                        <p>Ask me anything, upload images, or share files</p>
                        <div class="features">
                            <div class="feature">💬 Natural Conversation</div>
                            <div class="feature">🖼️ Image Analysis</div>
                            <div class="feature">📎 File Sharing</div>
                            <div class="feature">💾 Chat History</div>
                        </div>
                    </div>
                `;
                return;
            }
            
            container.innerHTML = currentMessages.map(msg => `
                <div class="message ${msg.role}">
                    <div class="message-content">
                        ${formatMessage(msg.content)}
                        ${msg.image ? `<img src="${msg.image}" class="message-image" onclick="showImage('${msg.image}')" alt="Image">` : ''}
                        ${msg.file ? `<div class="message-file" onclick="downloadFile('${msg.file}')">📄 ${escapeHtml(msg.fileName)}</div>` : ''}
                        <div class="message-time">${new Date(msg.timestamp).toLocaleTimeString()}</div>
                    </div>
                </div>
            `).join('');
            
            scrollToBottom();
        }

        // Format message with markdown
        function formatMessage(content) {
            content = content.replace(/\[([^\]]+)\]\(([^)]+)\)/g, '<a href="$2" target="_blank" style="color:#667eea">$1</a>');
            content = content.replace(/```(\w+)?\n([\s\S]+?)```/g, '<pre><code>$2</code></pre>');
            content = content.replace(/`([^`]+)`/g, '<code>$1</code>');
            content = content.replace(/\n/g, '<br>');
            return content;
        }

        // Send message
        async function sendMessage() {
            const input = document.getElementById('messageInput');
            const message = input.value.trim();
            
            if (!message || isTyping) return;
            
            input.value = '';
            input.style.height = 'auto';
            
            addMessage('user', message);
            
            showTypingIndicator();
            isTyping = true;
            
            try {
                const response = await fetch('/api/chat', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        message: message,
                        history: currentMessages.slice(-10)
                    })
                });
                
                const data = await response.json();
                hideTypingIndicator();
                isTyping = false;
                
                if (data.success) {
                    addMessage('assistant', data.response);
                } else {
                    addMessage('assistant', 'Sorry, I encountered an error. Please try again.');
                }
            } catch (error) {
                hideTypingIndicator();
                isTyping = false;
                addMessage('assistant', 'Network error. Please check your connection.');
            }
        }

        // Add message
        function addMessage(role, content, image = null, file = null, fileName = null) {
            const message = {
                role: role,
                content: content,
                timestamp: Date.now(),
                image: image,
                file: file,
                fileName: fileName
            };
            
            currentMessages.push(message);
            chats[currentSessionId].messages = currentMessages;
            chats[currentSessionId].timestamp = Date.now();
            
            if (currentMessages.length === 1 && role === 'user') {
                chats[currentSessionId].title = content.substring(0, 30) + (content.length > 30 ? '...' : '');
            }
            
            localStorage.setItem('chats', JSON.stringify(chats));
            renderMessages();
            renderChatList();
        }

        // Upload image
        async function uploadImage(input) {
            const file = input.files[0];
            if (!file) return;
            
            const formData = new FormData();
            formData.append('image', file);
            
            showTypingIndicator();
            isTyping = true;
            
            try {
                const response = await fetch('/api/analyze-image', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                hideTypingIndicator();
                isTyping = false;
                
                if (data.success) {
                    addMessage('user', `📸 Analyzing image: ${file.name}`, data.image_preview);
                    addMessage('assistant', data.analysis);
                } else {
                    addMessage('assistant', 'Error analyzing image: ' + data.error);
                }
            } catch (error) {
                hideTypingIndicator();
                isTyping = false;
                addMessage('assistant', 'Error uploading image');
            }
            
            input.value = '';
        }

        // Upload file
        async function uploadFile(input) {
            const file = input.files[0];
            if (!file) return;
            
            const formData = new FormData();
            formData.append('file', file);
            
            showTypingIndicator();
            isTyping = true;
            
            try {
                const response = await fetch('/api/upload-file', {
                    method: 'POST',
                    body: formData
                });
                
                const data = await response.json();
                hideTypingIndicator();
                isTyping = false;
                
                if (data.success) {
                    addMessage('user', `📎 Uploaded file: ${file.name}`, null, data.file_path, file.name);
                    addMessage('assistant', `I've received your file "${file.name}" (${formatFileSize(file.size)}). You can download it from the chat.`);
                } else {
                    addMessage('assistant', 'Error uploading file');
                }
            } catch (error) {
                hideTypingIndicator();
                isTyping = false;
                addMessage('assistant', 'Error uploading file');
            }
            
            input.value = '';
        }

        // Download file
        function downloadFile(filePath) {
            window.open(`/download/${filePath}`, '_blank');
        }

        // Show image
        function showImage(src) {
            const modal = document.getElementById('imageModal');
            const modalImg = document.getElementById('modalImage');
            modal.style.display = 'block';
            modalImg.src = src;
        }

        function closeModal() {
            document.getElementById('imageModal').style.display = 'none';
        }

        // Typing indicator
        function showTypingIndicator() {
            const container = document.getElementById('messages');
            const indicator = document.createElement('div');
            indicator.id = 'typingIndicator';
            indicator.className = 'typing-indicator';
            indicator.innerHTML = '<span class="typing-dot"></span><span class="typing-dot"></span><span class="typing-dot"></span>';
            container.appendChild(indicator);
            scrollToBottom();
        }

        function hideTypingIndicator() {
            const indicator = document.getElementById('typingIndicator');
            if (indicator) indicator.remove();
        }

        // Scroll to bottom
        function scrollToBottom() {
            const container = document.getElementById('messages');
            container.scrollTop = container.scrollHeight;
        }

        // Toggle sidebar on mobile
        function toggleSidebar() {
            document.getElementById('sidebar').classList.toggle('open');
        }

        // Utility functions
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }

        function formatDate(timestamp) {
            const date = new Date(timestamp);
            const now = new Date();
            const diff = now - date;
            
            if (diff < 60000) return 'Just now';
            if (diff < 3600000) return `${Math.floor(diff / 60000)}m ago`;
            if (diff < 86400000) return `${Math.floor(diff / 3600000)}h ago`;
            return date.toLocaleDateString();
        }

        function formatFileSize(bytes) {
            if (bytes === 0) return '0 Bytes';
            const k = 1024;
            const sizes = ['Bytes', 'KB', 'MB', 'GB'];
            const i = Math.floor(Math.log(bytes) / Math.log(k));
            return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
        }

        // Auto-resize textarea
        document.getElementById('messageInput').addEventListener('input', function() {
            this.style.height = 'auto';
            this.style.height = Math.min(this.scrollHeight, 100) + 'px';
        });

        // Send on Enter
        document.getElementById('messageInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                sendMessage();
            }
        });

        // Show menu button on mobile
        if (window.innerWidth <= 768) {
            document.getElementById('menuBtn').style.display = 'block';
        }

        // Initialize
        loadChats();
    </script>
</body>
</html>
"""

# ==================== BACKEND API ROUTES ====================

def get_ai_response(prompt, history=None):
    """Get response from AI"""
    if not ai_available:
        responses = {
            "hello": "Hello! How can I help you today? 😊",
            "hi": "Hi there! What would you like to know?",
            "how are you": "I'm doing great! Thanks for asking!",
            "what is python": "Python is a high-level, interpreted programming language known for its simplicity and readability. It's great for beginners and professionals!",
            "what is ai": "Artificial Intelligence (AI) is the simulation of human intelligence in machines that are programmed to think and learn.",
            "help": "I can help you with:\n• Answering questions\n• Analyzing images\n• Processing files\n• Having conversations\n\nJust ask me anything!",
        }
        
        prompt_lower = prompt.lower()
        for key, response in responses.items():
            if key in prompt_lower:
                return response
        return f"I understand you're asking about '{prompt[:50]}'. Could you provide more details? I'm here to help! 💡"
    
    try:
        if history:
            chat = text_model.start_chat()
            for msg in history[-10:]:
                if msg['role'] == 'user':
                    chat.send_message(msg['content'])
            response = chat.send_message(prompt)
        else:
            response = text_model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"⚠️ AI Error: {str(e)}"

@app.route('/')
def index():
    """Main page"""
    return render_template_string(HTML_TEMPLATE, ai_available=ai_available)

@app.route('/api/chat', methods=['POST'])
def chat():
    """Chat API endpoint"""
    try:
        data = request.json
        message = data.get('message', '')
        history = data.get('history', [])
        
        if not message:
            return jsonify({'success': False, 'error': 'No message'}), 400
        
        response = get_ai_response(message, history)
        return jsonify({'success': True, 'response': response})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/analyze-image', methods=['POST'])
def analyze_image():
    """Analyze uploaded image"""
    try:
        if 'image' not in request.files:
            return jsonify({'success': False, 'error': 'No image'}), 400
        
        file = request.files['image']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file'}), 0
        
        image_bytes = file.read()
        image_base64 = base64.b64encode(image_bytes).decode('utf-8')
        image_preview = f"data:{file.content_type};base64,{image_base64}"
        
        if ai_available:
            try:
                img = Image.open(io.BytesIO(image_bytes))
                response = vision_model.generate_content(["Describe this image in detail", img])
                analysis = response.text
            except Exception as e:
                analysis = f"AI Analysis Error: {str(e)}"
        else:
            analysis = """📸 **Image Analysis Result** (Demo Mode)

This appears to be an interesting image! To get detailed AI analysis:
1. Get a free Gemini API key from: https://makersuite.google.com/app/apikey
2. Add it to the code: GEMINI_API_KEY = \"your-key-here\"
3. Restart the server

The AI can then describe:
- Objects and people in the image
- Colors and composition
- Context and mood
- Any text or details"""
        
        return jsonify({
            'success': True,
            'analysis': analysis,
            'image_preview': image_preview
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/upload-file', methods=['POST'])
def upload_file():
    """Upload file endpoint"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file'}), 400
        
        filename = str(uuid.uuid4()) + '_' + file.filename
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        return jsonify({
            'success': True,
            'file_path': filename,
            'file_name': file.filename,
            'file_size': os.path.getsize(filepath)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/download/<filename>')
def download_file(filename):
    """Download file"""
    try:
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.exists(filepath):
            return send_file(filepath, as_attachment=True)
        return "File not found", 404
    except Exception as e:
        return str(e), 404

# ==================== MAIN ====================

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🤖 AI CHATBOT - COMPLETE SINGLE FILE")
    print("="*60)
    print("\n✅ Server running successfully!")
    print("\n📱 ACCESS THE CHATBOT:")
    print(f"   → http://localhost:5000")
    print(f"   → http://{socket.gethostbyname(socket.gethostname())}:5000")
    print("\n" + "="*60)
    print("✨ FEATURES:")
    print("-"*60)
    print("✓ Text conversations")
    print("✓ Image upload & analysis")
    print("✓ File sharing")
    print("✓ Multiple chat sessions")
    print("✓ Chat history")
    print("✓ Modern UI")
    print("✓ Mobile responsive")
    print("="*60)
    
    if not ai_available:
        print("\n⚠️ DEMO MODE ACTIVE")
        print("To enable real AI:")
        print("1. Get API key: https://makersuite.google.com/app/apikey")
        print("2. Replace 'YOUR_GEMINI_API_KEY_HERE' with your key")
        print("3. Restart the server")
        print("\nThe chatbot works in demo mode with basic responses!")
    
    print("\n🎉 Ready! Press Ctrl+C to stop\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
