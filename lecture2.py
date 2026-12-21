# ==========================================================
# COMPLETE SMART AI CHATBOT WITH DATA MANAGEMENT
# TKINTER + OPENAI API + SQLITE DATABASE
# 100% WORKING WITH FULL DATA FEATURES
# ==========================================================

# INSTALL FIRST:
# pip install openai

# ==========================================================
# IMPORTS
# ==========================================================

import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk, filedialog
from openai import OpenAI
from datetime import datetime
import threading
import json
import os
import sqlite3
from tkinter import simpledialog

# ==========================================================
# DATABASE MANAGER CLASS
# ==========================================================

class DatabaseManager:
    def __init__(self, db_name="chatbot_data.db"):
        self.db_name = db_name
        self.create_tables()
    
    def get_connection(self):
        """Get database connection"""
        return sqlite3.connect(self.db_name)
    
    def create_tables(self):
        """Create all necessary tables"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                total_messages INTEGER DEFAULT 0,
                favorite_topics TEXT
            )
        ''')
        
        # Conversations table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                session_id TEXT,
                message TEXT,
                response TEXT,
                model_used TEXT,
                temperature REAL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Chat sessions table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS chat_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                session_name TEXT,
                start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                end_time TIMESTAMP,
                message_count INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        ''')
        
        # Settings table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS settings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                setting_key TEXT UNIQUE,
                setting_value TEXT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Feedback table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                conversation_id INTEGER,
                rating INTEGER,
                comment TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def create_user(self, username):
        """Create new user"""
        conn = self.get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute("INSERT INTO users (username) VALUES (?)", (username,))
            conn.commit()
            user_id = cursor.lastrowid
            conn.close()
            return user_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def get_user(self, username):
        """Get user by username"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, total_messages FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()
        return user
    
    def get_all_users(self):
        """Get all users"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT id, username, total_messages, created_at FROM users ORDER BY created_at DESC")
        users = cursor.fetchall()
        conn.close()
        return users
    
    def save_conversation(self, user_id, session_id, message, response, model, temperature):
        """Save conversation to database"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO conversations (user_id, session_id, message, response, model_used, temperature)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (user_id, session_id, message, response, model, temperature))
        
        # Update user message count
        cursor.execute("UPDATE users SET total_messages = total_messages + 1 WHERE id = ?", (user_id,))
        
        conn.commit()
        conv_id = cursor.lastrowid
        conn.close()
        return conv_id
    
    def create_session(self, user_id, session_name):
        """Create new chat session"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO chat_sessions (user_id, session_name)
            VALUES (?, ?)
        ''', (user_id, session_name))
        conn.commit()
        session_id = cursor.lastrowid
        conn.close()
        return str(session_id)
    
    def end_session(self, session_id):
        """End chat session"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE chat_sessions 
            SET end_time = CURRENT_TIMESTAMP, 
                message_count = (SELECT COUNT(*) FROM conversations WHERE session_id = ?)
            WHERE id = ?
        ''', (session_id, session_id))
        conn.commit()
        conn.close()
    
    def get_conversation_history(self, session_id, limit=50):
        """Get conversation history for a session"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT message, response, timestamp, model_used
            FROM conversations
            WHERE session_id = ?
            ORDER BY timestamp DESC
            LIMIT ?
        ''', (session_id, limit))
        history = cursor.fetchall()
        conn.close()
        return history[::-1]  # Return in chronological order
    
    def get_user_stats(self, user_id):
        """Get user statistics"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Total messages
        cursor.execute("SELECT total_messages FROM users WHERE id = ?", (user_id,))
        total_msgs = cursor.fetchone()[0]
        
        # Sessions count
        cursor.execute("SELECT COUNT(*) FROM chat_sessions WHERE user_id = ?", (user_id,))
        sessions = cursor.fetchone()[0]
        
        # Average response time (if tracked)
        cursor.execute('''
            SELECT AVG(JulianDay(timestamp) * 86400) 
            FROM conversations 
            WHERE user_id = ?
        ''', (user_id,))
        avg_time = cursor.fetchone()[0]
        
        # Favorite model
        cursor.execute('''
            SELECT model_used, COUNT(*) as count
            FROM conversations
            WHERE user_id = ?
            GROUP BY model_used
            ORDER BY count DESC
            LIMIT 1
        ''', (user_id,))
        fav_model = cursor.fetchone()
        
        conn.close()
        
        return {
            'total_messages': total_msgs,
            'sessions': sessions,
            'avg_response_time': avg_time if avg_time else 0,
            'favorite_model': fav_model[0] if fav_model else 'N/A'
        }
    
    def search_conversations(self, user_id, keyword):
        """Search conversations by keyword"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT message, response, timestamp
            FROM conversations
            WHERE user_id = ? AND (message LIKE ? OR response LIKE ?)
            ORDER BY timestamp DESC
            LIMIT 20
        ''', (user_id, f'%{keyword}%', f'%{keyword}%'))
        results = cursor.fetchall()
        conn.close()
        return results
    
    def delete_session(self, session_id):
        """Delete a chat session"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM conversations WHERE session_id = ?", (session_id,))
        cursor.execute("DELETE FROM chat_sessions WHERE id = ?", (session_id,))
        conn.commit()
        conn.close()
    
    def save_setting(self, key, value):
        """Save application setting"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO settings (setting_key, setting_value, updated_at)
            VALUES (?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(setting_key) 
            DO UPDATE SET setting_value = ?, updated_at = CURRENT_TIMESTAMP
        ''', (key, value, value))
        conn.commit()
        conn.close()
    
    def get_setting(self, key, default=None):
        """Get application setting"""
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT setting_value FROM settings WHERE setting_key = ?", (key,))
        result = cursor.fetchone()
        conn.close()
        return result[0] if result else default

# ==========================================================
# MAIN CHATBOT APPLICATION
# ==========================================================

class SmartChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Smart AI Chatbot Pro - Complete Data Edition")
        self.root.geometry("1200x800")
        self.root.config(bg="#0f0f0f")
        
        # Initialize database
        self.db = DatabaseManager()
        
        # Current user and session
        self.current_user_id = None
        self.current_username = None
        self.current_session_id = None
        
        # OpenAI client
        self.client = None
        self.api_key = self.db.get_setting("api_key", "")
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)
        
        # Conversation history for context
        self.context_history = []
        
        # Setup UI
        self.setup_ui()
        
        # Show login dialog
        self.root.after(100, self.show_login_dialog)
        
        # Bind closing event
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def setup_ui(self):
        """Setup complete user interface"""
        
        # ==========================================================
        # MAIN CONTAINER
        # ==========================================================
        main_container = tk.Frame(self.root, bg="#0f0f0f")
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # ==========================================================
        # LEFT SIDEBAR - Data & History
        # ==========================================================
        self.sidebar = tk.Frame(main_container, bg="#1a1a1a", width=300)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 5))
        self.sidebar.pack_propagate(False)
        
        # User info frame
        user_frame = tk.Frame(self.sidebar, bg="#2b2b2b", height=120)
        user_frame.pack(fill=tk.X, pady=(0, 10))
        user_frame.pack_propagate(False)
        
        self.user_label = tk.Label(
            user_frame,
            text="Not Logged In",
            font=("Segoe UI", 14, "bold"),
            fg="cyan",
            bg="#2b2b2b"
        )
        self.user_label.pack(pady=(20, 5))
        
        self.stats_label = tk.Label(
            user_frame,
            text="Messages: 0 | Sessions: 0",
            font=("Segoe UI", 10),
            fg="#888888",
            bg="#2b2b2b"
        )
        self.stats_label.pack()
        
        # Sessions list
        sessions_label = tk.Label(
            self.sidebar,
            text="📋 Chat Sessions",
            font=("Segoe UI", 12, "bold"),
            fg="white",
            bg="#1a1a1a"
        )
        sessions_label.pack(pady=(10, 5), anchor=tk.W, padx=10)
        
        # Sessions listbox
        self.sessions_listbox = tk.Listbox(
            self.sidebar,
            bg="#2b2b2b",
            fg="white",
            font=("Segoe UI", 10),
            height=8,
            selectbackground="#4caf50"
        )
        self.sessions_listbox.pack(fill=tk.X, padx=10, pady=(0, 10))
        self.sessions_listbox.bind("<Double-Button-1>", self.load_session)
        
        # Search frame
        search_frame = tk.Frame(self.sidebar, bg="#1a1a1a")
        search_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.search_entry = tk.Entry(
            search_frame,
            font=("Segoe UI", 10),
            bg="#2b2b2b",
            fg="white",
            insertbackground="white"
        )
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        self.search_entry.bind("<Return>", lambda e: self.search_conversations())
        
        search_btn = tk.Button(
            search_frame,
            text="🔍",
            font=("Segoe UI", 10),
            bg="#2196f3",
            fg="white",
            command=self.search_conversations
        )
        search_btn.pack(side=tk.RIGHT, padx=(5, 0))
        
        # Export button
        export_btn = tk.Button(
            self.sidebar,
            text="📥 Export Data",
            font=("Segoe UI", 10, "bold"),
            bg="#ff9800",
            fg="white",
            command=self.export_data
        )
        export_btn.pack(padx=10, pady=(0, 5), fill=tk.X)
        
        # Switch user button
        switch_user_btn = tk.Button(
            self.sidebar,
            text="👤 Switch User",
            font=("Segoe UI", 10, "bold"),
            bg="#9c27b0",
            fg="white",
            command=self.switch_user
        )
        switch_user_btn.pack(padx=10, pady=(0, 5), fill=tk.X)
        
        # ==========================================================
        # RIGHT SIDEBAR - Models & Settings
        # ==========================================================
        right_sidebar = tk.Frame(main_container, bg="#1a1a1a", width=250)
        right_sidebar.pack(side=tk.RIGHT, fill=tk.Y, padx=(5, 0))
        right_sidebar.pack_propagate(False)
        
        # Model selection
        model_frame = tk.LabelFrame(right_sidebar, text="AI Model", bg="#1a1a1a", fg="white", font=("Segoe UI", 10, "bold"))
        model_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.model_var = tk.StringVar(value="gpt-3.5-turbo")
        models = ["gpt-4", "gpt-4-turbo-preview", "gpt-3.5-turbo", "gpt-4.1-mini"]
        
        for model in models:
            rb = tk.Radiobutton(
                model_frame,
                text=model,
                variable=self.model_var,
                value=model,
                bg="#1a1a1a",
                fg="white",
                selectcolor="#1a1a1a",
                activebackground="#1a1a1a"
            )
            rb.pack(anchor=tk.W, padx=10, pady=2)
        
        # Temperature control
        temp_frame = tk.LabelFrame(right_sidebar, text="Creativity", bg="#1a1a1a", fg="white", font=("Segoe UI", 10, "bold"))
        temp_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.temp_var = tk.DoubleVar(value=0.7)
        self.temp_slider = tk.Scale(
            temp_frame,
            from_=0.0,
            to=1.0,
            orient=tk.HORIZONTAL,
            variable=self.temp_var,
            resolution=0.1,
            bg="#1a1a1a",
            fg="white",
            highlightthickness=0,
            length=180
        )
        self.temp_slider.pack(padx=10, pady=10)
        
        self.temp_label = tk.Label(
            temp_frame,
            text="Temperature: 0.7",
            font=("Segoe UI", 9),
            fg="#888888",
            bg="#1a1a1a"
        )
        self.temp_label.pack()
        self.temp_slider.configure(command=self.update_temp_label)
        
        # Settings button
        settings_btn = tk.Button(
            right_sidebar,
            text="⚙️ API Settings",
            font=("Segoe UI", 10, "bold"),
            bg="#f44336",
            fg="white",
            command=self.open_api_settings
        )
        settings_btn.pack(padx=10, pady=(0, 10), fill=tk.X)
        
        # Clear chat button
        clear_btn = tk.Button(
            right_sidebar,
            text="🗑️ Clear Chat",
            font=("Segoe UI", 10, "bold"),
            bg="#f44336",
            fg="white",
            command=self.clear_current_chat
        )
        clear_btn.pack(padx=10, pady=(0, 10), fill=tk.X)
        
        # ==========================================================
        # CHAT AREA (CENTER)
        # ==========================================================
        chat_container = tk.Frame(main_container, bg="#0f0f0f")
        chat_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        # Chat header
        chat_header = tk.Frame(chat_container, bg="#0f0f0f", height=50)
        chat_header.pack(fill=tk.X, pady=(5, 0))
        
        self.session_label = tk.Label(
            chat_header,
            text="Current Session: New Chat",
            font=("Segoe UI", 11, "bold"),
            fg="#4caf50",
            bg="#0f0f0f"
        )
        self.session_label.pack(side=tk.LEFT, padx=10)
        
        self.status_label = tk.Label(
            chat_header,
            text="● Ready",
            font=("Segoe UI", 10, "bold"),
            fg="lightgreen",
            bg="#0f0f0f"
        )
        self.status_label.pack(side=tk.RIGHT, padx=10)
        
        # Chat text area
        self.chat_area = scrolledtext.ScrolledText(
            chat_container,
            wrap=tk.WORD,
            font=("Segoe UI", 11),
            bg="#1e1e1e",
            fg="#e0e0e0",
            insertbackground="white",
            selectbackground="#264f78"
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Configure tags
        self.chat_area.tag_config("user", foreground="#4caf50", font=("Segoe UI", 11, "bold"))
        self.chat_area.tag_config("bot", foreground="#2196f3", font=("Segoe UI", 11, "bold"))
        self.chat_area.tag_config("system", foreground="#ff9800", font=("Segoe UI", 10, "italic"))
        self.chat_area.tag_config("timestamp", foreground="#757575", font=("Segoe UI", 8))
        
        # Input area
        input_frame = tk.Frame(chat_container, bg="#0f0f0f")
        input_frame.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.message_entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg="#2b2b2b",
            fg="white",
            insertbackground="white",
            relief=tk.FLAT
        )
        self.message_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8)
        self.message_entry.bind("<Return>", lambda e: self.send_message())
        
        send_btn = tk.Button(
            input_frame,
            text="📤 Send",
            font=("Segoe UI", 11, "bold"),
            bg="#4caf50",
            fg="white",
            padx=20,
            command=self.send_message
        )
        send_btn.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Footer
        footer = tk.Label(
            chat_container,
            text="💡 Tip: Your conversations are automatically saved to database | Double-click sessions to load history",
            font=("Segoe UI", 9),
            fg="#666666",
            bg="#0f0f0f"
        )
        footer.pack(pady=5)
    
    def update_temp_label(self, value):
        """Update temperature label"""
        self.temp_label.config(text=f"Temperature: {float(value):.1f}")
    
    def show_login_dialog(self):
        """Show login dialog for user selection"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Login - Smart Chatbot")
        dialog.geometry("400x450")
        dialog.config(bg="#1e1e1e")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        tk.Label(
            dialog,
            text="🤖 Welcome to Smart AI Chatbot",
            font=("Segoe UI", 16, "bold"),
            fg="cyan",
            bg="#1e1e1e"
        ).pack(pady=20)
        
        # User list frame
        list_frame = tk.Frame(dialog, bg="#1e1e1e")
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        tk.Label(
            list_frame,
            text="Select User:",
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg="#1e1e1e"
        ).pack(anchor=tk.W, pady=(0, 5))
        
        # Users listbox
        users_listbox = tk.Listbox(
            list_frame,
            bg="#2b2b2b",
            fg="white",
            font=("Segoe UI", 11),
            height=8,
            selectbackground="#4caf50"
        )
        users_listbox.pack(fill=tk.BOTH, expand=True)
        
        # Load users
        users = self.db.get_all_users()
        for user in users:
            users_listbox.insert(tk.END, f"{user[1]} ({user[2]} messages)")
        
        # New user frame
        new_user_frame = tk.Frame(dialog, bg="#1e1e1e")
        new_user_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(
            new_user_frame,
            text="Or Create New User:",
            font=("Segoe UI", 11, "bold"),
            fg="white",
            bg="#1e1e1e"
        ).pack(anchor=tk.W, pady=(0, 5))
        
        new_user_entry = tk.Entry(
            new_user_frame,
            font=("Segoe UI", 11),
            bg="#2b2b2b",
            fg="white",
            insertbackground="white"
        )
        new_user_entry.pack(fill=tk.X, ipady=5)
        
        def login():
            selection = users_listbox.curselection()
            if selection:
                user = users[selection[0]]
                self.current_user_id = user[0]
                self.current_username = user[1]
                self.create_new_session()
                dialog.destroy()
                self.update_user_display()
                self.load_sessions_list()
            elif new_user_entry.get().strip():
                username = new_user_entry.get().strip()
                user_id = self.db.create_user(username)
                if user_id:
                    self.current_user_id = user_id
                    self.current_username = username
                    self.create_new_session()
                    dialog.destroy()
                    self.update_user_display()
                    self.load_sessions_list()
                else:
                    messagebox.showerror("Error", "Username already exists!")
            else:
                messagebox.showwarning("Warning", "Please select or create a user!")
        
        tk.Button(
            dialog,
            text="Login",
            command=login,
            bg="#4caf50",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            padx=30,
            pady=5
        ).pack(pady=20)
    
    def update_user_display(self):
        """Update user information display"""
        stats = self.db.get_user_stats(self.current_user_id)
        self.user_label.config(text=f"👤 {self.current_username}")
        self.stats_label.config(text=f"Messages: {stats['total_messages']} | Sessions: {stats['sessions']}")
        
        # Display welcome message
        welcome_msg = f"✨ Welcome back, {self.current_username}! ✨\n\nTotal conversations: {stats['total_messages']}\nFavorite model: {stats['favorite_model']}\n\nHow can I help you today?\n"
        self.display_system_message(welcome_msg)
    
    def create_new_session(self):
        """Create a new chat session"""
        session_name = f"Chat {datetime.now().strftime('%Y-%m-%d %H:%M')}"
        self.current_session_id = self.db.create_session(self.current_user_id, session_name)
        self.session_label.config(text=f"Current Session: {session_name}")
        self.context_history = []
        
        # Clear chat area for new session
        self.chat_area.delete(1.0, tk.END)
        self.display_system_message(f"📝 New session started: {session_name}\n")
    
    def load_sessions_list(self):
        """Load all sessions for current user"""
        self.sessions_listbox.delete(0, tk.END)
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            SELECT id, session_name, message_count, start_time
            FROM chat_sessions
            WHERE user_id = ?
            ORDER BY start_time DESC
        ''', (self.current_user_id,))
        
        sessions = cursor.fetchall()
        for session in sessions:
            display_text = f"{session[1]} ({session[2]} msgs)"
            self.sessions_listbox.insert(tk.END, display_text)
            # Store session ID as a hidden attribute
            self.sessions_listbox.session_ids = getattr(self.sessions_listbox, 'session_ids', [])
            self.sessions_listbox.session_ids.append(session[0])
        
        conn.close()
    
    def load_session(self, event):
        """Load selected session"""
        selection = self.sessions_listbox.curselection()
        if selection:
            session_id = self.sessions_listbox.session_ids[selection[0]]
            self.current_session_id = str(session_id)
            
            # Get session name
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT session_name FROM chat_sessions WHERE id = ?", (session_id,))
            session_name = cursor.fetchone()[0]
            conn.close()
            
            self.session_label.config(text=f"Current Session: {session_name}")
            
            # Load conversation history
            self.chat_area.delete(1.0, tk.END)
            history = self.db.get_conversation_history(self.current_session_id, limit=100)
            
            for msg, response, timestamp, model in history:
                self.display_user_message(msg, timestamp)
                self.display_bot_message(response, timestamp)
            
            self.display_system_message(f"📂 Loaded session: {session_name}\n")
    
    def send_message(self):
        """Send user message and get AI response"""
        user_message = self.message_entry.get().strip()
        
        if not user_message:
            return
        
        if not self.api_key:
            messagebox.showwarning("API Key Required", "Please configure your OpenAI API key in settings!")
            return
        
        # Display user message
        self.display_user_message(user_message)
        
        # Clear entry
        self.message_entry.delete(0, tk.END)
        
        # Update status
        self.status_label.config(text="● Thinking...", fg="yellow")
        self.message_entry.config(state=tk.DISABLED)
        
        # Send to AI in thread
        threading.Thread(target=self.get_ai_response, args=(user_message,), daemon=True).start()
    
    def get_ai_response(self, user_message):
        """Get response from OpenAI API"""
        try:
            if not self.client:
                self.client = OpenAI(api_key=self.api_key)
            
            # Prepare messages with context
            messages = [
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant. Provide accurate, detailed, and friendly responses."
                }
            ]
            
            # Add context history
            for msg in self.context_history[-20:]:
                messages.append(msg)
            
            # Add current message
            messages.append({"role": "user", "content": user_message})
            
            # Get response
            response = self.client.chat.completions.create(
                model=self.model_var.get(),
                messages=messages,
                temperature=self.temp_var.get(),
                max_tokens=1000
            )
            
            reply = response.choices[0].message.content
            
            # Save to database
            self.db.save_conversation(
                self.current_user_id,
                self.current_session_id,
                user_message,
                reply,
                self.model_var.get(),
                self.temp_var.get()
            )
            
            # Update context history
            self.context_history.append({"role": "user", "content": user_message})
            self.context_history.append({"role": "assistant", "content": reply})
            
            # Display response
            self.root.after(0, lambda: self.display_bot_message(reply))
            
            # Update user stats
            stats = self.db.get_user_stats(self.current_user_id)
            self.root.after(0, lambda: self.stats_label.config(
                text=f"Messages: {stats['total_messages']} | Sessions: {stats['sessions']}"
            ))
            
        except Exception as e:
            error_msg = str(e)
            if "api_key" in error_msg.lower():
                error_msg = "Invalid API Key! Please check your settings."
            self.root.after(0, lambda: self.display_error_message(error_msg))
        
        finally:
            self.root.after(0, lambda: self.status_label.config(text="● Ready", fg="lightgreen"))
            self.root.after(0, lambda: self.message_entry.config(state=tk.NORMAL))
            self.root.after(0, lambda: self.message_entry.focus())
    
    def display_user_message(self, message, timestamp=None):
        """Display user message in chat area"""
        if not timestamp:
            timestamp = datetime.now().strftime("%I:%M:%S %p")
        
        self.chat_area.insert(tk.END, f"👤 You ", "user")
        self.chat_area.insert(tk.END, f"[{timestamp}]\n", "timestamp")
        self.chat_area.insert(tk.END, f"{message}\n\n", "user")
        self.chat_area.see(tk.END)
    
    def display_bot_message(self, message, timestamp=None):
        """Display bot message in chat area"""
        if not timestamp:
            timestamp = datetime.now().strftime("%I:%M:%S %p")
        
        self.chat_area.insert(tk.END, f"🤖 AI ", "bot")
        self.chat_area.insert(tk.END, f"[{timestamp}]\n", "timestamp")
        self.chat_area.insert(tk.END, f"{message}\n\n", "bot")
        self.chat_area.see(tk.END)
    
    def display_system_message(self, message):
        """Display system message"""
        self.chat_area.insert(tk.END, f"ℹ️ {message}\n\n", "system")
        self.chat_area.see(tk.END)
    
    def display_error_message(self, message):
        """Display error message"""
        self.chat_area.insert(tk.END, f"❌ Error: {message}\n\n", "system")
        self.chat_area.see(tk.END)
    
    def search_conversations(self):
        """Search through conversation history"""
        keyword = self.search_entry.get().strip()
        if not keyword:
            messagebox.showinfo("Search", "Please enter a search keyword")
            return
        
        results = self.db.search_conversations(self.current_user_id, keyword)
        
        if results:
            search_window = tk.Toplevel(self.root)
            search_window.title(f"Search Results: {keyword}")
            search_window.geometry("700x500")
            search_window.config(bg="#1e1e1e")
            
            result_area = scrolledtext.ScrolledText(
                search_window,
                wrap=tk.WORD,
                font=("Segoe UI", 10),
                bg="#2b2b2b",
                fg="white"
            )
            result_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            for msg, response, timestamp in results:
                result_area.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n", "separator")
                result_area.insert(tk.END, f"📅 {timestamp}\n", "timestamp")
                result_area.insert(tk.END, f"👤 You: {msg}\n\n", "user")
                result_area.insert(tk.END, f"🤖 AI: {response}\n\n", "bot")
            
            result_area.config(state=tk.DISABLED)
        else:
            messagebox.showinfo("Search Results", f"No results found for '{keyword}'")
    
    def export_data(self):
        """Export user data to JSON file"""
        if not self.current_user_id:
            return
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            initialfile=f"chatbot_export_{self.current_username}_{datetime.now().strftime('%Y%m%d')}.json"
        )
        
        if file_path:
            # Gather all data
            export_data = {
                "user": self.current_username,
                "export_date": datetime.now().isoformat(),
                "conversations": []
            }
            
            conn = self.db.get_connection()
            cursor = conn.cursor()
            cursor.execute('''
                SELECT message, response, timestamp, model_used, temperature
                FROM conversations
                WHERE user_id = ?
                ORDER BY timestamp
            ''', (self.current_user_id,))
            
            conversations = cursor.fetchall()
            for conv in conversations:
                export_data["conversations"].append({
                    "message": conv[0],
                    "response": conv[1],
                    "timestamp": conv[2],
                    "model": conv[3],
                    "temperature": conv[4]
                })
            
            conn.close()
            
            # Save to file
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(export_data, f, indent=2, ensure_ascii=False)
            
            messagebox.showinfo("Export Successful", f"Data exported to:\n{file_path}\n\nTotal conversations: {len(export_data['conversations'])}")
    
    def clear_current_chat(self):
        """Clear current chat display but keep in database"""
        if messagebox.askyesno("Clear Chat", "Clear current chat display? (History remains saved in database)"):
            self.chat_area.delete(1.0, tk.END)
            self.display_system_message("Chat display cleared. Your conversation history is still saved.\n")
    
    def switch_user(self):
        """Switch to different user"""
        if messagebox.askyesno("Switch User", "Switch to different user? Current session will be saved."):
            self.show_login_dialog()
    
    def open_api_settings(self):
        """Open API settings dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("API Settings")
        dialog.geometry("500x300")
        dialog.config(bg="#1e1e1e")
        dialog.resizable(False, False)
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(
            dialog,
            text="OpenAI API Configuration",
            font=("Segoe UI", 14, "bold"),
            fg="cyan",
            bg="#1e1e1e"
        ).pack(pady=20)
        
        # API Key entry
        key_frame = tk.Frame(dialog, bg="#1e1e1e")
        key_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(
            key_frame,
            text="API Key:",
            font=("Segoe UI", 11),
            fg="white",
            bg="#1e1e1e"
        ).pack(anchor=tk.W, pady=(0, 5))
        
        api_entry = tk.Entry(
            key_frame,
            font=("Segoe UI", 10),
            bg="#2b2b2b",
            fg="white",
            show="*",
            width=50
        )
        api_entry.pack(fill=tk.X, ipady=5)
        api_entry.insert(0, self.api_key)
        
        # Show/hide checkbox
        show_var = tk.BooleanVar()
        
        def toggle_show():
            api_entry.config(show="" if show_var.get() else "*")
        
        tk.Checkbutton(
            key_frame,
            text="Show API Key",
            variable=show_var,
            command=toggle_show,
            bg="#1e1e1e",
            fg="white",
            selectcolor="#1e1e1e"
        ).pack(anchor=tk.W, pady=(5, 0))
        
        # Info text
        info_text = "💡 Get your API key from: https://platform.openai.com/api-keys\n⚠️ Keep your API key secure!"
        tk.Label(
            dialog,
            text=info_text,
            font=("Segoe UI", 9),
            fg="#888888",
            bg="#1e1e1e",
            justify=tk.LEFT
        ).pack(pady=(20, 10))
        
        def save_api_key():
            new_key = api_entry.get().strip()
            if new_key:
                self.api_key = new_key
                self.db.save_setting("api_key", new_key)
                self.client = OpenAI(api_key=new_key)
                messagebox.showinfo("Success", "API key saved successfully!")
                dialog.destroy()
            else:
                messagebox.showwarning("Warning", "Please enter a valid API key")
        
        btn_frame = tk.Frame(dialog, bg="#1e1e1e")
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame,
            text="Save",
            command=save_api_key,
            bg="#4caf50",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            padx=30,
            pady=5
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame,
            text="Cancel",
            command=dialog.destroy,
            bg="#f44336",
            fg="white",
            font=("Segoe UI", 11, "bold"),
            padx=30,
            pady=5
        ).pack(side=tk.LEFT, padx=5)
    
    def on_closing(self):
        """Handle window closing"""
        if self.current_session_id:
            self.db.end_session(self.current_session_id)
        
        if messagebox.askokcancel("Quit", "Exit Smart AI Chatbot?"):
            self.root.destroy()

# ==========================================================
# RUN APPLICATION
# ==========================================================

if __name__ == "__main__":
    root = tk.Tk()
    app = SmartChatbot(root)
    root.mainloop()
