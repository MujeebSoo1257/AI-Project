# 🔒 Flask VPN System - Complete VPN Platform

A fully functional VPN and proxy server built with Flask. Access this system from ANY device on your network to browse securely and anonymously.

## ✨ Features

- ✅ **Web Proxy Browser** - Browse any website through the VPN proxy
- ✅ **User Authentication** - Create accounts and login to the VPN
- ✅ **Request Caching** - Fast browsing with intelligent caching (30-second cache)
- ✅ **Real-time Logs** - Monitor all proxy requests and activities
- ✅ **Active Session Tracking** - See who's connected to your VPN
- ✅ **Cross-platform Support** - Works on Windows, Mac, Linux
- ✅ **Network Accessibility** - Connect from any device on the same network

## 🚀 Quick Start

### Option 1: One-Click Start (Windows)
```bash
run_vpn.bat
```

### Option 2: Manual Start (All Platforms)

**Step 1: Create Virtual Environment**
```bash
python -m venv .venv
```

**Step 2: Activate Virtual Environment**

Windows:
```bash
.venv\Scripts\activate
```

Mac/Linux:
```bash
source .venv/bin/activate
```

**Step 3: Install Dependencies**
```bash
pip install -r requirements.txt
```

**Step 4: Run the VPN System**
```bash
python "vpn system.py"
```

## 📱 How to Access

After starting the server, you'll see:

```
✅ VPN Server is RUNNING successfully!

📱 ACCESS FROM ANY DEVICE:
   └─ http://localhost:5000 (This computer)
   └─ http://192.168.x.x:5000 (Other devices on same network)
```

### From This Computer
Open browser: **http://localhost:5000**

### From Another Device on Same Network
1. Find your computer's IP address (shown in the startup message)
2. Open browser: **http://YOUR_IP:5000**

## 📖 Usage Guide

### 1. **Create VPN Account**
   - Go to **🔐 Authentication** tab
   - Enter username and password
   - Click **"Create Account"**

### 2. **Login to VPN**
   - Enter your credentials
   - Click **"Login"**
   - See success message: "✅ Logged in as: [username]"

### 3. **Browse Securely**
   - Go to **🌐 Web Proxy Browser**
   - Enter any URL (e.g., `google.com` or `https://github.com`)
   - Click **"Go →"** or press Enter
   - Your traffic is now routed through the VPN!

### 4. **Use Quick Access**
   - Click preset buttons: Google, GitHub, Stack Overflow, Reddit
   - Instant access to popular sites

### 5. **Monitor Activity**
   - Check **📊 Logs** tab for real-time activity
   - View all connected users in **👥 Connected Users** section

## 🔧 API Endpoints

The VPN system also provides API endpoints:

```
GET  /                    - Main VPN interface
GET  /api/info            - Get server information
POST /api/register        - Create new VPN account
POST /api/login           - Login to VPN
GET  /api/users           - Get active users
GET  /api/logs            - Get system logs
POST /api/clear-logs      - Clear logs
GET  /api/stats           - Get statistics
GET  /proxy?url=<url>     - Proxy a specific URL
```

## 📊 Dashboard Statistics

The dashboard displays:
- **Active Users** - Number of connected users
- **Proxy Requests** - Total requests processed
- **Cache Hits** - Successful cache retrievals
- **Uptime** - Server running time

## 🛡️ Security Features

- Password hashing using SHA256
- Session management with secure tokens
- Request filtering and logging
- Cross-origin request handling
- HTML content modification for relative URLs

## ⚙️ Configuration

### Cache Duration
Edit the `CACHE_DURATION` variable in the code:
```python
CACHE_DURATION = 30  # seconds
```

### Server Port
By default, the server runs on port 5000. Change it in:
```python
app.run(host='0.0.0.0', port=5000)
```

### Session Timeout
Sessions expire after 1 hour. Modify in the `get_users()` function:
```python
if current_time - session['login_time'] > 3600:  # 1 hour
```

## 📋 Requirements

- Python 3.8+
- Flask 3.1.3
- Requests 2.34.2
- urllib3 2.7.0
- Werkzeug 3.1.8

All dependencies are listed in `requirements.txt`

## 🐛 Troubleshooting

### Port Already in Use
If port 5000 is already in use, change it in the code:
```python
app.run(host='0.0.0.0', port=8080)  # Use port 8080 instead
```

### Cannot Connect from Another Device
1. Make sure both devices are on the same network
2. Disable firewall or add port exception
3. Check that the server IP is correct (shown at startup)

### SSL Certificate Errors
The system automatically disables SSL warnings for proxy functionality. This is normal.

### Browser Won't Load Pages
- Check internet connection
- Try a different website
- Clear browser cache
- Check logs for errors

## 📝 Example Usage Scenarios

### 1. Access from Mobile on Same WiFi
```
1. Get your computer's IP (e.g., 192.168.1.100)
2. On mobile, open: http://192.168.1.100:5000
3. Create account and login
4. Browse websites through VPN
```

### 2. Monitor VPN Activity
```
1. Open Dashboard on one window
2. Have friends connect from their devices
3. Watch real-time logs and user connections
4. See statistics update in real-time
```

### 3. Use as Web Proxy
```
1. Direct access: http://localhost:5000/proxy?url=https://google.com
2. API request: GET /api/users
3. Get server info: GET /api/info
```

## 🎯 Performance Tips

- Use cache intelligently - same URLs load faster
- Keep active sessions under 50 for best performance
- Monitor logs to identify slow websites
- Clear old sessions regularly

## ⚠️ Important Notes

- This VPN system works on the **same network only**
- It's not a true VPN (no encryption outside your network)
- For production use, implement SSL/TLS certificates
- Use strong passwords for VPN accounts
- Regularly monitor logs for suspicious activity

## 📞 Support

If you encounter issues:
1. Check the logs in the dashboard
2. Verify all dependencies are installed: `pip install -r requirements.txt`
3. Make sure the port is not blocked by firewall
4. Try restarting the server

## 🚀 Advanced Features

### Custom Blocking
Add domains to block in the `vpn_data['blocked_domains']` list

### Rate Limiting
Implement rate limiting in the `@app.route('/proxy')` function

### SSL/TLS Support
For production, add SSL certificates to Flask configuration

## 📄 License

Free to use and modify for personal or educational purposes.

---

**🎉 Enjoy your secure VPN platform! Start with `run_vpn.bat` or follow the Quick Start guide.**

**Happy browsing! 🔒**
