
# app.py - Complete working version
from flask import Flask, request, render_template_string, send_from_directory, jsonify
import os
import socket
import hashlib
from datetime import datetime
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 500 * 1024 * 1024  # 500MB max

UPLOAD_FOLDER = 'shared_files'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Store messages
messages = []

def get_local_ip():
    """Get actual local IP address"""
    try:
        # This gets the real IP address
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def get_file_size(path):
    size = os.path.getsize(path)
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size < 1024.0:
            return f"{size:.1f} {unit}"
        size /= 1024.0
    return f"{size:.1f} TB"

# HTML Template
TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LAN File Share</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        
        .header {
            background: white;
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 20px;
            text-align: center;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }
        
        .header h1 {
            font-size: 2.5em;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }
        
        .ip-box {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            border-radius: 15px;
            margin-top: 20px;
        }
        
        .ip-address {
            font-size: 1.5em;
            font-family: monospace;
            background: rgba(255,255,255,0.2);
            padding: 10px;
            border-radius: 10px;
            display: inline-block;
            margin-top: 10px;
            word-break: break-all;
        }
        
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-bottom: 20px;
        }
        
        .card {
            background: white;
            border-radius: 20px;
            padding: 25px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }
        
        .card h2 {
            margin-bottom: 20px;
            color: #333;
            border-bottom: 3px solid #667eea;
            padding-bottom: 10px;
        }
        
        input[type="file"] {
            width: 100%;
            padding: 10px;
            border: 2px dashed #ddd;
            border-radius: 10px;
            margin-bottom: 15px;
        }
        
        button {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 10px;
            cursor: pointer;
            font-size: 16px;
            font-weight: bold;
            width: 100%;
        }
        
        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 20px rgba(102,126,234,0.4);
        }
        
        textarea {
            width: 100%;
            padding: 10px;
            border: 2px solid #ddd;
            border-radius: 10px;
            margin-bottom: 15px;
            resize: vertical;
            font-family: inherit;
        }
        
        .file-list, .message-list {
            max-height: 400px;
            overflow-y: auto;
            margin-top: 20px;
        }
        
        .file-item, .message-item {
            background: #f8f9fa;
            padding: 12px;
            margin-bottom: 10px;
            border-radius: 10px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .file-info {
            flex: 1;
        }
        
        .file-name {
            font-weight: bold;
            word-break: break-all;
        }
        
        .file-size {
            font-size: 0.8em;
            color: #666;
        }
        
        .download-btn {
            background: #28a745;
            padding: 5px 15px;
            width: auto;
            margin-left: 10px;
        }
        
        .delete-btn {
            background: #dc3545;
            padding: 5px 15px;
            width: auto;
            margin-left: 5px;
        }
        
        .message-text {
            flex: 1;
        }
        
        .message-time {
            font-size: 0.7em;
            color: #999;
            margin-left: 10px;
        }
        
        .toast {
            position: fixed;
            bottom: 20px;
            right: 20px;
            background: #28a745;
            color: white;
            padding: 12px 24px;
            border-radius: 10px;
            z-index: 1000;
            animation: slideIn 0.3s ease-out;
        }
        
        @keyframes slideIn {
            from {
                transform: translateX(100%);
                opacity: 0;
            }
            to {
                transform: translateX(0);
                opacity: 1;
            }
        }
        
        @media (max-width: 768px) {
            .grid {
                grid-template-columns: 1fr;
            }
            .ip-address {
                font-size: 1em;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📡 LAN File Share</h1>
            <p>Share files and messages across your local network</p>
            <div class="ip-box">
                <strong>🌐 Connect from other devices using:</strong><br>
                <div class="ip-address" id="ipAddress">Loading...</div>
                <small style="display: block; margin-top: 10px;">Make sure all devices are on the SAME WiFi network</small>
            </div>
        </div>
        
        <div class="grid">
            <!-- File Upload Section -->
            <div class="card">
                <h2>📤 Upload Files</h2>
                <form id="uploadForm">
                    <input type="file" id="fileInput" required>
                    <button type="submit">Upload File</button>
                </form>
                
                <div id="fileList" class="file-list">
                    <div style="text-align: center; color: #999;">Loading files...</div>
                </div>
            </div>
            
            <!-- Messages Section -->
            <div class="card">
                <h2>💬 Public Messages</h2>
                <form id="messageForm">
                    <textarea id="messageInput" rows="3" placeholder="Share a message with everyone on the network..."></textarea>
                    <button type="submit">Send Message</button>
                </form>
                
                <div id="messageList" class="message-list">
                    <div style="text-align: center; color: #999;">No messages yet</div>
                </div>
            </div>
        </div>
    </div>
    
    <script>
        let currentIP = '';
        
        // Get IP address
        fetch('/api/ip')
            .then(res => res.json())
            .then(data => {
                currentIP = data.ip;
                document.getElementById('ipAddress').innerHTML = 
                    `<a href="http://${data.ip}:5000" target="_blank" style="color: white; text-decoration: none;">http://${data.ip}:5000</a>`;
            });
        
        // Load files
        async function loadFiles() {
            try {
                const response = await fetch('/api/files');
                const files = await response.json();
                const fileListDiv = document.getElementById('fileList');
                
                if (files.length === 0) {
                    fileListDiv.innerHTML = '<div style="text-align: center; color: #999;">No files uploaded yet</div>';
                    return;
                }
                
                fileListDiv.innerHTML = files.map(file => `
                    <div class="file-item">
                        <div class="file-info">
                            <div class="file-name">${escapeHtml(file.name)}</div>
                            <div class="file-size">${file.size}</div>
                        </div>
                        <div>
                            <button class="download-btn" onclick="downloadFile('${escapeHtml(file.name)}')">Download</button>
                            <button class="delete-btn" onclick="deleteFile('${escapeHtml(file.name)}')">Delete</button>
                        </div>
                    </div>
                `).join('');
            } catch (error) {
                console.error('Error loading files:', error);
            }
        }
        
        // Load messages
        async function loadMessages() {
            try {
                const response = await fetch('/api/messages');
                const messages = await response.json();
                const messageListDiv = document.getElementById('messageList');
                
                if (messages.length === 0) {
                    messageListDiv.innerHTML = '<div style="text-align: center; color: #999;">No messages yet</div>';
                    return;
                }
                
                messageListDiv.innerHTML = messages.map(msg => `
                    <div class="file-item">
                        <div class="message-text">
                            <strong>📢 ${escapeHtml(msg.user)}:</strong><br>
                            ${escapeHtml(msg.content)}
                        </div>
                        <div class="message-time">${msg.time}</div>
                    </div>
                `).join('');
            } catch (error) {
                console.error('Error loading messages:', error);
            }
        }
        
        // Upload file
        document.getElementById('uploadForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const fileInput = document.getElementById('fileInput');
            const file = fileInput.files[0];
            
            if (!file) {
                showToast('Please select a file first', 'error');
                return;
            }
            
            const formData = new FormData();
            formData.append('file', file);
            
            showToast('Uploading...', 'info');
            
            try {
                const response = await fetch('/api/upload', {
                    method: 'POST',
                    body: formData
                });
                const data = await response.json();
                
                if (data.success) {
                    showToast(data.message, 'success');
                    fileInput.value = '';
                    loadFiles();
                } else {
                    showToast(data.message, 'error');
                }
            } catch (error) {
                showToast('Upload failed', 'error');
            }
        });
        
        // Send message
        document.getElementById('messageForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const messageInput = document.getElementById('messageInput');
            const message = messageInput.value.trim();
            
            if (!message) {
                showToast('Please enter a message', 'error');
                return;
            }
            
            try {
                const response = await fetch('/api/message', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ message: message })
                });
                const data = await response.json();
                
                if (data.success) {
                    showToast(data.message, 'success');
                    messageInput.value = '';
                    loadMessages();
                } else {
                    showToast(data.message, 'error');
                }
            } catch (error) {
                showToast('Failed to send message', 'error');
            }
        });
        
        // Download file
        async function downloadFile(filename) {
            window.location.href = `/download/${encodeURIComponent(filename)}`;
            showToast('Download started', 'success');
        }
        
        // Delete file
        async function deleteFile(filename) {
            if (!confirm(`Delete ${filename}?`)) return;
            
            try {
                const response = await fetch(`/api/delete/${encodeURIComponent(filename)}`, {
                    method: 'DELETE'
                });
                const data = await response.json();
                
                if (data.success) {
                    showToast(data.message, 'success');
                    loadFiles();
                } else {
                    showToast(data.message, 'error');
                }
            } catch (error) {
                showToast('Delete failed', 'error');
            }
        }
        
        // Show toast notification
        function showToast(message, type = 'success') {
            const toast = document.createElement('div');
            toast.className = 'toast';
            toast.style.background = type === 'error' ? '#dc3545' : '#28a745';
            toast.textContent = message;
            document.body.appendChild(toast);
            
            setTimeout(() => {
                toast.remove();
            }, 3000);
        }
        
        // Escape HTML
        function escapeHtml(text) {
            const div = document.createElement('div');
            div.textContent = text;
            return div.innerHTML;
        }
        
        // Auto refresh every 5 seconds
        loadFiles();
        loadMessages();
        setInterval(() => {
            loadFiles();
            loadMessages();
        }, 5000);
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    return render_template_string(TEMPLATE)

@app.route('/api/ip')
def get_ip():
    return jsonify({'ip': get_local_ip()})

@app.route('/api/files')
def get_files():
    files = []
    for filename in os.listdir(UPLOAD_FOLDER):
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.isfile(filepath):
            files.append({
                'name': filename,
                'size': get_file_size(filepath)
            })
    return jsonify(files)

@app.route('/api/upload', methods=['POST'])
def upload_file():
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': 'No file provided'})
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'message': 'No file selected'})
        
        filename = secure_filename(file.filename)
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        
        # Handle duplicate filenames
        counter = 1
        name, ext = os.path.splitext(filename)
        while os.path.exists(filepath):
            filename = f"{name}_{counter}{ext}"
            filepath = os.path.join(UPLOAD_FOLDER, filename)
            counter += 1
        
        file.save(filepath)
        return jsonify({'success': True, 'message': f'✅ {filename} uploaded successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Upload failed: {str(e)}'})

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(UPLOAD_FOLDER, filename, as_attachment=True)

@app.route('/api/delete/<filename>', methods=['DELETE'])
def delete_file(filename):
    try:
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        if os.path.exists(filepath):
            os.remove(filepath)
            return jsonify({'success': True, 'message': f'✅ {filename} deleted!'})
        return jsonify({'success': False, 'message': 'File not found'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Delete failed: {str(e)}'})

@app.route('/api/message', methods=['POST'])
def add_message():
    try:
        data = request.json
        message = data.get('message', '').strip()
        
        if message:
            messages.append({
                'user': socket.gethostname(),
                'content': message[:500],
                'time': datetime.now().strftime('%H:%M:%S')
            })
            
            # Keep only last 100 messages
            while len(messages) > 100:
                messages.pop(0)
            
            return jsonify({'success': True, 'message': '✅ Message sent!'})
        return jsonify({'success': False, 'message': 'Message cannot be empty'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/api/messages')
def get_messages():
    return jsonify(messages[-50:])  # Return last 50 messages

if __name__ == '__main__':
    local_ip = get_local_ip()
    
    print("\n" + "="*60)
    print("🚀 LAN FILE SHARE APP IS RUNNING!")
    print("="*60)
    print(f"\n📱 On THIS computer open:")
    print(f"   http://localhost:5000")
    print(f"\n🌍 On OTHER devices (phone/tablet/other PC) open:")
    print(f"   http://{local_ip}:5000")
    print("\n" + "="*60)
    print("\n⚠️ TROUBLESHOOTING TIPS:")
    print("-"*60)
    print("1. Make sure ALL devices are on the SAME WiFi network")
    print("2. Disable Windows Firewall temporarily to test:")
    print("   → Control Panel → Windows Defender Firewall")
    print("   → Turn off firewall (test only, turn back on after)")
    print("3. On mobile, use Chrome or Firefox browser")
    print("4. Type the EXACT IP address shown above into mobile browser")
    print("5. If still not working, restart your router")
    print("="*60 + "\n")
    
    # Run on all network interfaces
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)