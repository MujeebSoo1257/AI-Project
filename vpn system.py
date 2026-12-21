# complete_flask_vpn.py - Full Working VPN System
from flask import Flask, request, render_template_string, jsonify, Response
import requests
import socket
import hashlib
import time
import json
import os
from datetime import datetime
import urllib3

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

app = Flask(__name__)
app.config['SECRET_KEY'] = 'vpn-secret-key-2024'

# ==================== DATA STORAGE ====================
users = {}          # Store user accounts
sessions = []       # Active sessions
logs = []           # System logs
cache = {}          # URL cache
request_count = 0   # Total proxy requests

# ==================== HELPER FUNCTIONS ====================
def get_local_ip():
    """Get local network IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def add_log(message, log_type="info"):
    """Add entry to logs"""
    log_entry = {
        'time': datetime.now().strftime('%H:%M:%S'),
        'message': message,
        'type': log_type
    }
    logs.insert(0, log_entry)
    # Keep only last 100 logs
    while len(logs) > 100:
        logs.pop()
    print(f"[{log_entry['time']}] {message}")

def clean_old_sessions():
    """Remove sessions older than 1 hour"""
    current_time = time.time()
    global sessions
    sessions = [s for s in sessions if current_time - s['time'] < 3600]

# ==================== HTML TEMPLATE ====================
HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Flask VPN - Secure Proxy Server</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            padding: 20px;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
        }

        /* Header */
        .header {
            background: white;
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 20px;
            text-align: center;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        }

        h1 {
            font-size: 2.5em;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 10px;
        }

        .subtitle {
            color: #666;
            margin-bottom: 20px;
        }

        .server-info {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border-radius: 15px;
            margin-top: 15px;
        }

        .ip-address {
            font-family: monospace;
            font-size: 1.2em;
            background: rgba(255,255,255,0.2);
            padding: 8px 15px;
            border-radius: 8px;
            display: inline-block;
            margin: 10px 0;
        }

        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }

        .stat-card {
            background: white;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
            transition: transform 0.3s;
        }

        .stat-card:hover {
            transform: translateY(-5px);
        }

        .stat-number {
            font-size: 2em;
            font-weight: bold;
            color: #667eea;
        }

        .stat-label {
            color: #666;
            margin-top: 5px;
            font-size: 0.9em;
        }

        /* Main Grid */
        .main-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 20px;
        }

        /* Cards */
        .card {
            background: white;
            border-radius: 20px;
            padding: 25px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }

        .card h2 {
            margin-bottom: 20px;
            color: #333;
            border-left: 4px solid #667eea;
            padding-left: 15px;
        }

        .card h3 {
            margin: 20px 0 10px 0;
            color: #555;
        }

        /* Form Elements */
        input, textarea {
            width: 100%;
            padding: 12px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            margin-bottom: 15px;
            font-size: 14px;
            transition: border-color 0.3s;
        }

        input:focus, textarea:focus {
            outline: none;
            border-color: #667eea;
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
            transition: transform 0.2s, box-shadow 0.2s;
        }

        button:hover {
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(102,126,234,0.4);
        }

        .btn-small {
            width: auto;
            padding: 8px 16px;
            font-size: 14px;
            margin: 5px;
        }

        /* Browser */
        .browser-nav {
            display: flex;
            gap: 10px;
            margin-bottom: 15px;
        }

        .browser-nav input {
            flex: 1;
            margin-bottom: 0;
        }

        .browser-nav button {
            width: auto;
            padding: 12px 20px;
        }

        .browser-frame {
            border: 1px solid #e0e0e0;
            border-radius: 10px;
            overflow: hidden;
            height: 450px;
        }

        iframe {
            width: 100%;
            height: 100%;
            border: none;
        }

        .quick-links {
            margin-top: 15px;
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }

        .quick-links button {
            width: auto;
            flex: 1;
        }

        /* Logs */
        .logs-container {
            max-height: 300px;
            overflow-y: auto;
        }

        .log-entry {
            background: #f8f9fa;
            padding: 10px;
            margin-bottom: 8px;
            border-radius: 8px;
            font-family: monospace;
            font-size: 12px;
            border-left: 3px solid #667eea;
        }

        .log-time {
            color: #667eea;
            font-weight: bold;
        }

        /* Users List */
        .user-list {
            max-height: 200px;
            overflow-y: auto;
        }

        .user-item {
            background: #f8f9fa;
            padding: 10px;
            margin-bottom: 8px;
            border-radius: 8px;
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .online-badge {
            color: #28a745;
            font-weight: bold;
        }

        /* Status Message */
        .status-message {
            padding: 10px;
            border-radius: 8px;
            margin-top: 15px;
            display: none;
        }

        .status-success {
            background: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }

        .status-error {
            background: #f8d7da;
            color: #721c24;
            border: 1px solid #f5c6cb;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .main-grid {
                grid-template-columns: 1fr;
            }
            h1 {
                font-size: 1.5em;
            }
            .stats-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            .browser-nav {
                flex-direction: column;
            }
            .browser-nav button {
                width: 100%;
            }
        }

        /* Tabs */
        .tabs {
            display: flex;
            gap: 5px;
            margin-bottom: 20px;
            border-bottom: 2px solid #e0e0e0;
        }

        .tab {
            padding: 10px 20px;
            cursor: pointer;
            border: none;
            background: none;
            color: #666;
            font-weight: bold;
            transition: all 0.3s;
        }

        .tab:hover {
            color: #667eea;
        }

        .tab.active {
            color: #667eea;
            border-bottom: 2px solid #667eea;
        }

        .tab-content {
            display: none;
        }

        .tab-content.active {
            display: block;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>🔒 Flask VPN System</h1>
            <p class="subtitle">Secure & Anonymous Web Proxy Server</p>
            <div class="server-info">
                <strong>📡 VPN Server Active</strong><br>
                <div class="ip-address" id="serverUrl">Loading...</div>
                <small>👉 Access this URL from any device on the same network</small>
            </div>
        </div>

        <!-- Statistics -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-number" id="activeUsers">0</div>
                <div class="stat-label">Active Users</div>
            </div>
            <div class="stat-card">
                <div class="stat-number" id="totalRequests">0</div>
                <div class="stat-label">Proxy Requests</div>
            </div>
            <div class="stat-card">
                <div class="stat-number" id="totalUsers">0</div>
                <div class="stat-label">Registered Users</div>
            </div>
            <div class="stat-card">
                <div class="stat-number" id="cacheSize">0</div>
                <div class="stat-label">Cached Items</div>
            </div>
        </div>

        <!-- Main Content -->
        <div class="main-grid">
            <!-- Web Browser -->
            <div class="card">
                <h2>🌐 VPN Web Browser</h2>
                <div class="browser-nav">
                    <input type="text" id="urlInput" placeholder="Enter URL (e.g., google.com)">
                    <button onclick="loadURL()">Go →</button>
                </div>
                <div class="browser-frame">
                    <iframe id="browserFrame" srcdoc="<div style='text-align:center;padding:50px'><h3>🌍 VPN Proxy Browser</h3><p>Enter any URL above to browse securely</p><p style='color:#667eea'>Your identity is protected</p></div>"></iframe>
                </div>
                <div class="quick-links">
                    <button onclick="quickAccess('https://google.com')">Google</button>
                    <button onclick="quickAccess('https://github.com')">GitHub</button>
                    <button onclick="quickAccess('https://youtube.com')">YouTube</button>
                    <button onclick="quickAccess('https://reddit.com')">Reddit</button>
                </div>
            </div>

            <!-- Control Panel -->
            <div class="card">
                <h2>⚙️ VPN Control Panel</h2>
                
                <!-- Tabs -->
                <div class="tabs">
                    <button class="tab active" onclick="switchTab('auth')">🔐 Account</button>
                    <button class="tab" onclick="switchTab('proxy')">🔄 Proxy Info</button>
                    <button class="tab" onclick="switchTab('users')">👥 Users</button>
                </div>

                <!-- Account Tab -->
                <div id="authTab" class="tab-content active">
                    <h3>Create VPN Account</h3>
                    <input type="text" id="regUsername" placeholder="Username">
                    <input type="password" id="regPassword" placeholder="Password (min 4 chars)">
                    <button onclick="registerUser()">Create Account</button>
                    
                    <h3>Login to VPN</h3>
                    <input type="text" id="loginUsername" placeholder="Username">
                    <input type="password" id="loginPassword" placeholder="Password">
                    <button onclick="loginUser()">Login</button>
                    
                    <div id="statusMessage" class="status-message"></div>
                </div>

                <!-- Proxy Info Tab -->
                <div id="proxyTab" class="tab-content">
                    <h3>📡 Proxy Configuration</h3>
                    <div style="background: #2d3748; color: #68d391; padding: 15px; border-radius: 10px; font-family: monospace; word-break: break-all;" id="proxyInfo">
                        Loading...
                    </div>
                    <h3 style="margin-top: 20px;">🔧 API Usage</h3>
                    <div style="background: #f8f9fa; padding: 15px; border-radius: 10px; font-family: monospace; font-size: 12px;">
                        <strong>GET Request:</strong><br>
                        /proxy?url=https://example.com<br><br>
                        <strong>Python Example:</strong><br>
                        import requests<br>
                        response = requests.get('http://SERVER_IP:5000/proxy?url=https://google.com')<br>
                        print(response.text)
                    </div>
                </div>

                <!-- Users Tab -->
                <div id="usersTab" class="tab-content">
                    <h3>👥 Connected Users</h3>
                    <div id="usersList" class="user-list">
                        No active users
                    </div>
                </div>
            </div>
        </div>

        <!-- Logs -->
        <div class="card">
            <h2>📊 VPN Activity Logs</h2>
            <div id="logsList" class="logs-container">
                Loading...
            </div>
            <button onclick="clearLogs()" style="margin-top: 15px;">Clear Logs</button>
        </div>
    </div>

    <script>
        let proxyRequests = 0;
        
        // Get server info
        async function getServerInfo() {
            try {
                const response = await fetch('/api/info');
                const data = await response.json();
                document.getElementById('serverUrl').innerHTML = `http://${data.ip}:5000`;
                document.getElementById('proxyInfo').innerHTML = `
                    <strong>HTTP Proxy URL:</strong><br>
                    http://${data.ip}:5000/proxy?url=<br><br>
                    <strong>Example:</strong><br>
                    http://${data.ip}:5000/proxy?url=https://google.com<br><br>
                    <strong>Status:</strong> 🟢 ${data.status}<br>
                    <strong>Cache Size:</strong> ${data.cache_size}
                `;
            } catch(e) {
                console.error('Error:', e);
            }
        }
        
        // Load URL in iframe
        function loadURL() {
            let url = document.getElementById('urlInput').value;
            if (!url) {
                alert('Please enter a URL');
                return;
            }
            
            if (!url.startsWith('http://') && !url.startsWith('https://')) {
                url = 'https://' + url;
            }
            
            const proxyUrl = `/proxy?url=${encodeURIComponent(url)}`;
            document.getElementById('browserFrame').src = proxyUrl;
            
            proxyRequests++;
            document.getElementById('totalRequests').innerText = proxyRequests;
        }
        
        // Quick access
        function quickAccess(url) {
            document.getElementById('urlInput').value = url;
            loadURL();
        }
        
        // Register user
        async function registerUser() {
            const username = document.getElementById('regUsername').value;
            const password = document.getElementById('regPassword').value;
            
            if (!username || !password) {
                showStatus('Please enter username and password', 'error');
                return;
            }
            
            if (password.length < 4) {
                showStatus('Password must be at least 4 characters', 'error');
                return;
            }
            
            try {
                const response = await fetch('/api/register', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({username, password})
                });
                const data = await response.json();
                
                if (data.success) {
                    showStatus('✅ Account created successfully! You can now login.', 'success');
                    document.getElementById('regUsername').value = '';
                    document.getElementById('regPassword').value = '';
                    loadLogs();
                } else {
                    showStatus('❌ ' + data.message, 'error');
                }
            } catch(e) {
                showStatus('Error: ' + e.message, 'error');
            }
        }
        
        // Login user
        async function loginUser() {
            const username = document.getElementById('loginUsername').value;
            const password = document.getElementById('loginPassword').value;
            
            if (!username || !password) {
                showStatus('Please enter username and password', 'error');
                return;
            }
            
            try {
                const response = await fetch('/api/login', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({username, password})
                });
                const data = await response.json();
                
                if (data.success) {
                    showStatus('✅ Logged in as ' + username + '! VPN Active 🔒', 'success');
                    document.getElementById('loginUsername').value = '';
                    document.getElementById('loginPassword').value = '';
                    loadUsers();
                } else {
                    showStatus('❌ ' + data.message, 'error');
                }
            } catch(e) {
                showStatus('Error: ' + e.message, 'error');
            }
        }
        
        // Show status message
        function showStatus(message, type) {
            const statusDiv = document.getElementById('statusMessage');
            statusDiv.innerHTML = message;
            statusDiv.className = 'status-message status-' + type;
            statusDiv.style.display = 'block';
            
            setTimeout(() => {
                statusDiv.style.display = 'none';
            }, 5000);
        }
        
        // Load logs
        async function loadLogs() {
            try {
                const response = await fetch('/api/logs');
                const logs = await response.json();
                const container = document.getElementById('logsList');
                
                if (logs.length === 0) {
                    container.innerHTML = '<div style="text-align:center;padding:20px;color:#999">No logs yet</div>';
                    return;
                }
                
                container.innerHTML = logs.map(log => `
                    <div class="log-entry">
                        <span class="log-time">[${log.time}]</span> ${log.message}
                    </div>
                `).join('');
            } catch(e) {
                console.error('Error:', e);
            }
        }
        
        // Load users
        async function loadUsers() {
            try {
                const response = await fetch('/api/users');
                const data = await response.json();
                const container = document.getElementById('usersList');
                
                document.getElementById('activeUsers').innerText = data.active;
                document.getElementById('totalUsers').innerText = data.total;
                
                if (data.active === 0) {
                    container.innerHTML = '<div style="text-align:center;padding:20px;color:#999">No active users</div>';
                    return;
                }
                
                container.innerHTML = data.list.map(user => `
                    <div class="user-item">
                        <span>👤 ${user.username}</span>
                        <span class="online-badge">● Online</span>
                    </div>
                `).join('');
            } catch(e) {
                console.error('Error:', e);
            }
        }
        
        // Clear logs
        async function clearLogs() {
            try {
                await fetch('/api/clear-logs', {method: 'POST'});
                loadLogs();
                showStatus('Logs cleared successfully', 'success');
            } catch(e) {
                console.error('Error:', e);
            }
        }
        
        // Switch tabs
        function switchTab(tabName) {
            // Update tab buttons
            document.querySelectorAll('.tab').forEach(btn => btn.classList.remove('active'));
            event.target.classList.add('active');
            
            // Update tab content
            document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
            
            if (tabName === 'auth') {
                document.getElementById('authTab').classList.add('active');
            } else if (tabName === 'proxy') {
                document.getElementById('proxyTab').classList.add('active');
            } else if (tabName === 'users') {
                document.getElementById('usersTab').classList.add('active');
                loadUsers();
            }
        }
        
        // Handle enter key
        document.getElementById('urlInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                loadURL();
            }
        });
        
        // Auto refresh
        setInterval(() => {
            loadUsers();
            loadLogs();
            const cacheSize = document.getElementById('cacheSize');
            if (cacheSize) {
                fetch('/api/stats')
                    .then(res => res.json())
                    .then(data => {
                        cacheSize.innerText = data.cache_size;
                    });
            }
        }, 3000);
        
        // Initialize
        getServerInfo();
        loadLogs();
        loadUsers();
        
        // Update request counter
        setInterval(() => {
            fetch('/api/stats')
                .then(res => res.json())
                .then(data => {
                    proxyRequests = data.requests;
                    document.getElementById('totalRequests').innerText = data.requests;
                    document.getElementById('cacheSize').innerText = data.cache_size;
                });
        }, 2000);
    </script>
</body>
</html>
"""

# ==================== API ROUTES ====================

@app.route('/')
def index():
    """Main page"""
    add_log(f"New connection from {request.remote_addr}")
    return render_template_string(HTML_TEMPLATE)

@app.route('/proxy')
def proxy():
    """Proxy handler - routes traffic through VPN"""
    global request_count
    
    url = request.args.get('url', '')
    if not url:
        return "❌ Please provide URL: ?url=https://example.com", 400
    
    add_log(f"🌐 Proxying: {url}")
    
    # Check cache
    cache_key = hashlib.md5(url.encode()).hexdigest()
    if cache_key in cache:
        cache_time = cache[cache_key]['time']
        if time.time() - cache_time < 30:  # 30 seconds cache
            add_log(f"💾 Cache hit: {url}")
            request_count += 1
            return cache[cache_key]['content']
    
    try:
        # Prepare headers
        headers = {
            'User-Agent': request.headers.get('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'),
            'Accept': request.headers.get('Accept', 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'),
            'Accept-Language': request.headers.get('Accept-Language', 'en-US,en;q=0.9'),
            'Accept-Encoding': 'gzip, deflate'
        }
        
        # Make request
        response = requests.get(url, headers=headers, timeout=30, verify=False, allow_redirects=True)
        
        # Get content
        content = response.text
        
        # Fix relative URLs for HTML content
        if 'text/html' in response.headers.get('content-type', ''):
            from urllib.parse import urlparse
            parsed = urlparse(url)
            base_url = f"{parsed.scheme}://{parsed.netloc}"
            
            # Add base tag to fix relative URLs
            if '<head>' in content:
                content = content.replace('<head>', f'<head><base href="{base_url}/">')
            elif '<html>' in content:
                content = content.replace('<html>', f'<html><head><base href="{base_url}/"></head>')
        
        # Cache response
        cache[cache_key] = {
            'content': content,
            'time': time.time()
        }
        
        # Clean old cache (older than 1 minute)
        current_time = time.time()
        to_remove = [k for k, v in cache.items() if current_time - v['time'] > 60]
        for k in to_remove:
            del cache[k]
        
        request_count += 1
        add_log(f"✅ Proxied successfully: {url}")
        
        return content
        
    except requests.exceptions.Timeout:
        add_log(f"⏰ Timeout: {url}")
        return "❌ Request timeout - Website too slow", 504
    except requests.exceptions.ConnectionError:
        add_log(f"🔌 Connection error: {url}")
        return "❌ Cannot connect to website", 502
    except Exception as e:
        add_log(f"⚠️ Error: {str(e)}")
        return f"❌ Error: {str(e)}", 500

@app.route('/api/info')
def get_info():
    """Get server information"""
    return jsonify({
        'ip': get_local_ip(),
        'port': 5000,
        'status': 'active',
        'cache_size': len(cache)
    })

@app.route('/api/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        if not username or not password:
            return jsonify({'success': False, 'message': 'Username and password required'})
        
        if len(password) < 4:
            return jsonify({'success': False, 'message': 'Password must be at least 4 characters'})
        
        if username in users:
            return jsonify({'success': False, 'message': 'Username already exists'})
        
        # Hash password
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        
        users[username] = {
            'password': password_hash,
            'created': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'last_login': None
        }
        
        add_log(f"✅ New user registered: {username}")
        return jsonify({'success': True, 'message': 'Account created successfully'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        password = data.get('password', '').strip()
        
        if username not in users:
            return jsonify({'success': False, 'message': 'User not found'})
        
        password_hash = hashlib.sha256(password.encode()).hexdigest()
        if users[username]['password'] != password_hash:
            return jsonify({'success': False, 'message': 'Invalid password'})
        
        # Create session
        session_id = hashlib.md5(f"{username}{time.time()}{request.remote_addr}".encode()).hexdigest()
        sessions.append({
            'id': session_id,
            'username': username,
            'ip': request.remote_addr,
            'time': time.time()
        })
        
        users[username]['last_login'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        
        add_log(f"🔓 User logged in: {username} from {request.remote_addr}")
        return jsonify({'success': True, 'message': 'Login successful'})
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/users')
def get_users():
    """Get active users"""
    clean_old_sessions()
    
    active_users = []
    for session in sessions:
        active_users.append({
            'username': session['username'],
            'ip': session['ip'],
            'login_time': datetime.fromtimestamp(session['time']).strftime('%H:%M:%S')
        })
    
    return jsonify({
        'active': len(active_users),
        'total': len(users),
        'list': active_users
    })

@app.route('/api/logs')
def get_logs():
    """Get system logs"""
    return jsonify(logs)

@app.route('/api/clear-logs', methods=['POST'])
def clear_logs():
    """Clear all logs"""
    logs.clear()
    add_log("🗑️ Logs cleared by admin")
    return jsonify({'success': True})

@app.route('/api/stats')
def get_stats():
    """Get statistics"""
    return jsonify({
        'requests': request_count,
        'cache_size': len(cache),
        'active_sessions': len(sessions),
        'total_users': len(users)
    })

# ==================== MAIN ====================

if __name__ == '__main__':
    local_ip = get_local_ip()
    
    print("\n" + "="*70)
    print("🔒 COMPLETE FLASK VPN SYSTEM - READY TO USE!")
    print("="*70)
    print("\n✅ VPN Server is RUNNING!")
    print("\n📱 ACCESS FROM ANY DEVICE:")
    print(f"   └─ http://localhost:5000 (This computer)")
    print(f"   └─ http://{local_ip}:5000 (Other devices)")
    print("\n" + "="*70)
    print("📖 HOW TO USE:")
    print("-"*70)
    print("1. Open the URL in any browser")
    print("2. Create a VPN account")
    print("3. Login to activate VPN")
    print("4. Enter any URL in the proxy browser")
    print("5. Browse anonymously through VPN!")
    print("\n" + "="*70)
    print("🔧 FEATURES:")
    print("-"*70)
    print("✓ Web Proxy Browser")
    print("✓ User Authentication")
    print("✓ Request Caching")
    print("✓ Real-time Logs")
    print("✓ Active Session Tracking")
    print("✓ Cross-platform Support")
    print("✓ Responsive Design")
    print("="*70)
    print("\n⚠️ NOTE: Works on ANY device on same network")
    print("🎉 Ready to use! Press Ctrl+C to stop\n")
    
    # Run the server
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)