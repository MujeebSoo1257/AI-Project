import tkinter as tk
from tkinter import scrolledtext, messagebox, filedialog
import os
import datetime

class ChatGPTClone:
    def __init__(self, root):
        self.root = root
        self.root.title("ChatGPT-Style Chatbot with File Handling")
        self.root.geometry("800x650")
        self.root.configure(bg='#343541')
        
        self.conversation_history = []
        self.setup_gui()
        
        self.add_bot_message("Hello! I'm your AI assistant. I can help with conversations AND file operations.\n\n"
                            "💬 **Chat normally** - Just type your message\n"
                            "📁 **File commands** - Type: /save, /load, /delete, /list\n"
                            "❓ **Help** - Type /help\n\n"
                            "Try saying: 'Hello!' or '/save notes.txt My important notes'")
        
    def setup_gui(self):
        main_frame = tk.Frame(self.root, bg='#343541')
        main_frame.pack(fill='both', expand=True)
        
        self.chat_display = scrolledtext.ScrolledText(
            main_frame, wrap=tk.WORD, font=("Segoe UI", 11),
            bg='#343541', fg='#ececec', relief=tk.FLAT,
            padx=20, pady=10, spacing1=5, spacing2=5
        )
        self.chat_display.pack(fill='both', expand=True, padx=10, pady=10)
        self.chat_display.config(state='disabled')
        
        self.chat_display.tag_config("user", foreground="#ececec", font=("Segoe UI", 11, "bold"))
        self.chat_display.tag_config("bot", foreground="#11c7c7", font=("Segoe UI", 11))
        self.chat_display.tag_config("system", foreground="#e6b02e", font=("Segoe UI", 10, "italic"))
        self.chat_display.tag_config("error", foreground="#ef4444", font=("Segoe UI", 10))
        
        input_frame = tk.Frame(main_frame, bg='#40414f')
        input_frame.pack(fill='x', padx=10, pady=(0, 10))
        
        self.input_entry = tk.Text(input_frame, height=3, wrap=tk.WORD,
                                   font=("Segoe UI", 11), bg='#40414f',
                                   fg='#ececec', insertbackground='#ececec',
                                   relief=tk.FLAT, padx=15, pady=10)
        self.input_entry.pack(side='left', fill='x', expand=True, padx=(0, 10))
        self.input_entry.bind("<Return>", self.send_message)
        
        btn_frame = tk.Frame(input_frame, bg='#40414f')
        btn_frame.pack(side='right')
        
        self.send_btn = tk.Button(btn_frame, text="Send", command=self.send_message,
                                 bg='#19c37d', fg='white', font=("Segoe UI", 10, "bold"),
                                 relief=tk.FLAT, cursor='hand2', padx=20, pady=8)
        self.send_btn.pack(pady=5)
        
        toolbar = tk.Frame(main_frame, bg='#202123', height=40)
        toolbar.pack(fill='x', side='bottom')
        toolbar.pack_propagate(False)
        
        buttons = [
            ("📁 New Chat", self.new_chat),
            ("💾 Save Chat", self.save_chat),
            ("📂 Load Chat", self.load_chat),
            ("📄 Files", self.show_file_menu),
            ("❓ Help", self.show_help)
        ]
        
        for text, cmd in buttons:
            btn = tk.Button(toolbar, text=text, command=cmd,
                           bg='#202123', fg='#ececec', font=("Segoe UI", 9),
                           relief=tk.FLAT, cursor='hand2', padx=15)
            btn.pack(side='left', padx=5, pady=5)
        
        self.status = tk.Label(main_frame, text="● Ready", bd=0, anchor='w',
                              bg='#202123', fg='#8e8ea0', font=("Segoe UI", 8))
        self.status.pack(side='bottom', fill='x')
        
    def add_bot_message(self, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, "🤖 ChatGPT: ", "bot")
        self.chat_display.insert(tk.END, f"{message}\n\n", "bot")
        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')
        self.conversation_history.append(("bot", message))
        
    def add_user_message(self, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, "👤 You: ", "user")
        self.chat_display.insert(tk.END, f"{message}\n\n", "user")
        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')
        self.conversation_history.append(("user", message))
        
    def add_system_message(self, message, is_error=False):
        tag = "error" if is_error else "system"
        self.chat_display.config(state='normal')
        self.chat_display.insert(tk.END, f"💡 {message}\n\n", tag)
        self.chat_display.see(tk.END)
        self.chat_display.config(state='disabled')
        
    def send_message(self, event=None):
        message = self.input_entry.get("1.0", tk.END).strip()
        if not message:
            return "break"
            
        self.input_entry.delete("1.0", tk.END)
        
        if message.startswith('/'):
            self.handle_command(message)
        else:
            self.add_user_message(message)
            self.generate_ai_response(message)
            
        self.status.config(text="● Ready", fg="#8e8ea0")
        return "break"
        
    def generate_ai_response(self, user_message):
        self.status.config(text="● Typing...", fg="#19c37d")
        self.root.update()
        
        user_lower = user_message.lower()
        
        if any(word in user_lower for word in ['hello', 'hi', 'hey']):
            response = "Hello! How can I help you today? 😊"
        elif 'how are you' in user_lower:
            response = "I'm doing great! Thanks for asking. How can I assist you?"
        elif 'name' in user_lower:
            response = "I'm your AI assistant, like ChatGPT! I can chat and help with files."
        elif 'file' in user_lower or 'save' in user_lower:
            response = "I can help with files! Try:\n• /save filename.txt content\n• /load filename.txt\n• /list\n• /delete filename.txt"
        elif 'thank' in user_lower:
            response = "You're welcome! Feel free to ask anything else."
        elif 'bye' in user_lower or 'goodbye' in user_lower:
            response = "Goodbye! Have a great day! 👋"
        else:
            response = f"I understand you said: \"{user_message}\"\n\nAs an AI assistant, I can:\n• Have conversations\n• Save/load files with /commands\n• Save this chat\n\nWhat would you like to do?"
            
        self.add_bot_message(response)
        
    def handle_command(self, command):
        parts = command[1:].split(maxsplit=2)
        if not parts:
            self.add_system_message("Commands: /save, /load, /delete, /list, /help, /new, /savechat, /loadchat")
            return
            
        cmd = parts[0].lower()
        
        if cmd == "save" and len(parts) >= 3:
            self.save_file(parts[1], parts[2])
        elif cmd == "load" and len(parts) == 2:
            self.load_file(parts[1])
        elif cmd == "delete" and len(parts) == 2:
            self.delete_file(parts[1])
        elif cmd == "list":
            self.list_files()
        elif cmd == "help":
            self.show_help()
        elif cmd == "new":
            self.new_chat()
        elif cmd == "savechat" and len(parts) == 2:
            self.save_chat_to_file(parts[1])
        elif cmd == "loadchat" and len(parts) == 2:
            self.load_chat_from_file(parts[1])
        else:
            self.add_system_message(f"Unknown command: /{cmd}. Type /help for commands", True)
            
    def save_file(self, filename, content):
        try:
            if not filename.endswith('.txt'):
                filename += '.txt'
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(content)
            self.add_system_message(f"✓ File '{filename}' saved successfully!")
            self.status.config(text=f"Saved: {filename}")
        except Exception as e:
            self.add_system_message(f"✗ Error saving: {str(e)}", True)
            
    def load_file(self, filename):
        try:
            if not os.path.exists(filename) and not filename.endswith('.txt'):
                test_name = filename + '.txt'
                if os.path.exists(test_name):
                    filename = test_name
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            preview = content[:500] + "..." if len(content) > 500 else content
            self.add_system_message(f"📄 Loaded '{filename}':\n\n{preview}")
            self.status.config(text=f"Loaded: {filename}")
        except FileNotFoundError:
            self.add_system_message(f"✗ File '{filename}' not found!", True)
        except Exception as e:
            self.add_system_message(f"✗ Error loading: {str(e)}", True)
            
    def delete_file(self, filename):
        try:
            if not os.path.exists(filename) and not filename.endswith('.txt'):
                test_name = filename + '.txt'
                if os.path.exists(test_name):
                    filename = test_name
            confirm = messagebox.askyesno("Confirm Delete", f"Delete '{filename}'?")
            if confirm:
                os.remove(filename)
                self.add_system_message(f"✓ File '{filename}' deleted!")
                self.status.config(text=f"Deleted: {filename}")
            else:
                self.add_system_message("Deletion cancelled")
        except FileNotFoundError:
            self.add_system_message(f"✗ File '{filename}' not found!", True)
        except Exception as e:
            self.add_system_message(f"✗ Error deleting: {str(e)}", True)
            
    def list_files(self):
        try:
            files = [f for f in os.listdir('.') if f.endswith('.txt') and os.path.isfile(f)]
            if files:
                file_list = "\n".join([f"• {f}" for f in files])
                self.add_system_message(f"📁 Found {len(files)} file(s):\n\n{file_list}")
                self.status.config(text=f"Found {len(files)} files")
            else:
                self.add_system_message("No .txt files found")
        except Exception as e:
            self.add_system_message(f"✗ Error: {str(e)}", True)
            
    def show_file_menu(self):
        menu = tk.Menu(self.root, tearoff=0, bg='#40414f', fg='#ececec')
        menu.add_command(label="📝 Save Chat", command=self.save_chat)
        menu.add_command(label="📂 Load Chat", command=self.load_chat)
        menu.add_separator()
        menu.add_command(label="📄 List Files", command=self.list_files)
        menu.post(self.root.winfo_pointerx(), self.root.winfo_pointery())
        
    def new_chat(self):
        confirm = messagebox.askyesno("New Chat", "Clear current conversation?")
        if confirm:
            self.chat_display.config(state='normal')
            self.chat_display.delete(1.0, tk.END)
            self.chat_display.config(state='disabled')
            self.conversation_history = []
            self.add_bot_message("✨ New conversation started! How can I help you?")
            self.status.config(text="New chat started")
            
    def save_chat(self):
        filename = filedialog.asksaveasfilename(defaultextension=".txt",
                                                filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if filename:
            self.save_chat_to_file(filename)
            
    def save_chat_to_file(self, filename):
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(f"ChatGPT Conversation\n")
                f.write(f"Date: {datetime.datetime.now()}\n")
                f.write("="*50 + "\n\n")
                for sender, msg in self.conversation_history:
                    f.write(f"{sender.upper()}: {msg}\n\n")
            self.add_system_message(f"✓ Chat saved to '{filename}'")
        except Exception as e:
            self.add_system_message(f"✗ Error saving chat: {str(e)}", True)
            
    def load_chat(self):
        filename = filedialog.askopenfilename(filetypes=[("Text files", "*.txt"), ("All files", "*.*")])
        if filename:
            self.load_chat_from_file(filename)
            
    def load_chat_from_file(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()
            self.new_chat()
            self.add_system_message(f"📖 Loaded chat from '{filename}':\n\n{content[:1000]}...")
        except Exception as e:
            self.add_system_message(f"✗ Error loading chat: {str(e)}", True)
            
    def show_help(self):
        help_text = """
=== 🤖 CHATGPT CLONE COMMANDS ===

💬 Chat Normally: Just type any message

📁 File Operations:
   /save <filename> <content>  - Save text to file
   /load <filename>             - Load and display file
   /delete <filename>           - Delete a file
   /list                        - List all .txt files

💾 Chat Management:
   /new                         - Start new conversation
   /savechat <filename>         - Save current chat
   /loadchat <filename>         - Load previous chat

❓ Help: /help

💡 Try these:
   Hello! How are you?
   /save mynotes.txt Important note
   /load mynotes.txt
   /list
        """
        self.add_system_message(help_text)
        
    def on_closing(self):
        if messagebox.askokcancel("Quit", "Save conversation before closing?"):
            self.save_chat()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatGPTClone(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()