import tkinter as tk
from tkinter import scrolledtext, messagebox, ttk
from datetime import datetime
import json
import os

class ProgrammingCourseChatbot:
    def __init__(self, root):
        self.root = root
        self.root.title("💻 Programming Hub - Course Management Chatbot")
        self.root.geometry("750x750")
        self.root.resizable(True, True)
        self.root.configure(bg='#1e1e2e')
        
        # Complete courses data
        self.courses = {
            # AI & Data Science
            "Artificial Intelligence": {
                "duration": "6 months", "fee": "$599", "level": "Advanced",
                "prerequisites": "Python Basics", "category": "AI & Data Science"
            },
            "Machine Learning": {
                "duration": "5 months", "fee": "$549", "level": "Advanced",
                "prerequisites": "Python, Mathematics", "category": "AI & Data Science"
            },
            "Deep Learning": {
                "duration": "4 months", "fee": "$499", "level": "Expert",
                "prerequisites": "Machine Learning", "category": "AI & Data Science"
            },
            
            # Programming Languages
            "Python Programming": {
                "duration": "3 months", "fee": "$299", "level": "Beginner to Advanced",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "Java Programming": {
                "duration": "4 months", "fee": "$349", "level": "Beginner to Advanced",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "JavaScript Programming": {
                "duration": "3 months", "fee": "$299", "level": "Beginner to Advanced",
                "prerequisites": "HTML, CSS Basics", "category": "Programming Languages"
            },
            "C++ Programming": {
                "duration": "3 months", "fee": "$279", "level": "Intermediate",
                "prerequisites": "C Basics", "category": "Programming Languages"
            },
            "C Programming": {
                "duration": "2.5 months", "fee": "$249", "level": "Beginner",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "PHP Programming": {
                "duration": "3 months", "fee": "$279", "level": "Intermediate",
                "prerequisites": "HTML, CSS", "category": "Programming Languages"
            },
            "C# Programming": {
                "duration": "3.5 months", "fee": "$329", "level": "Intermediate",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "Ruby Programming": {
                "duration": "3 months", "fee": "$289", "level": "Beginner",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "Swift Programming": {
                "duration": "3 months", "fee": "$299", "level": "Intermediate",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "Kotlin Programming": {
                "duration": "3 months", "fee": "$299", "level": "Intermediate",
                "prerequisites": "Java Basics", "category": "Programming Languages"
            },
            "Go Programming": {
                "duration": "3 months", "fee": "$289", "level": "Intermediate",
                "prerequisites": "None", "category": "Programming Languages"
            },
            "Rust Programming": {
                "duration": "3 months", "fee": "$299", "level": "Advanced",
                "prerequisites": "Systems Programming", "category": "Programming Languages"
            },
            
            # Web Development
            "HTML5 & CSS3": {
                "duration": "2 months", "fee": "$199", "level": "Beginner",
                "prerequisites": "None", "category": "Web Development"
            },
            "Advanced CSS (SASS/SCSS)": {
                "duration": "1.5 months", "fee": "$179", "level": "Intermediate",
                "prerequisites": "CSS3", "category": "Web Development"
            },
            "React.js": {
                "duration": "4 months", "fee": "$399", "level": "Intermediate",
                "prerequisites": "JavaScript, ES6", "category": "Web Development"
            },
            "Angular": {
                "duration": "4 months", "fee": "$399", "level": "Intermediate",
                "prerequisites": "TypeScript, JavaScript", "category": "Web Development"
            },
            "Vue.js": {
                "duration": "3.5 months", "fee": "$379", "level": "Intermediate",
                "prerequisites": "JavaScript", "category": "Web Development"
            },
            "Node.js": {
                "duration": "3.5 months", "fee": "$369", "level": "Intermediate",
                "prerequisites": "JavaScript", "category": "Web Development"
            },
            "Django": {
                "duration": "4 months", "fee": "$389", "level": "Intermediate",
                "prerequisites": "Python", "category": "Web Development"
            },
            "Flask": {
                "duration": "3 months", "fee": "$349", "level": "Intermediate",
                "prerequisites": "Python", "category": "Web Development"
            },
            "Spring Boot": {
                "duration": "4 months", "fee": "$399", "level": "Advanced",
                "prerequisites": "Java", "category": "Web Development"
            },
            
            # Database
            "SQL & Database Design": {
                "duration": "2.5 months", "fee": "$249", "level": "Beginner",
                "prerequisites": "None", "category": "Database"
            },
            "MongoDB": {
                "duration": "2 months", "fee": "$229", "level": "Intermediate",
                "prerequisites": "JavaScript", "category": "Database"
            },
            "PostgreSQL": {
                "duration": "2.5 months", "fee": "$259", "level": "Intermediate",
                "prerequisites": "SQL Basics", "category": "Database"
            },
            
            # Mobile Development
            "Android Development": {
                "duration": "4.5 months", "fee": "$449", "level": "Intermediate",
                "prerequisites": "Java/Kotlin", "category": "Mobile Development"
            },
            "iOS Development": {
                "duration": "4.5 months", "fee": "$449", "level": "Intermediate",
                "prerequisites": "Swift", "category": "Mobile Development"
            },
            "React Native": {
                "duration": "4 months", "fee": "$429", "level": "Intermediate",
                "prerequisites": "React.js", "category": "Mobile Development"
            },
            "Flutter": {
                "duration": "4 months", "fee": "$429", "level": "Intermediate",
                "prerequisites": "Dart", "category": "Mobile Development"
            },
            
            # Game Development
            "Unity Game Development": {
                "duration": "5 months", "fee": "$499", "level": "Intermediate",
                "prerequisites": "C#", "category": "Game Development"
            },
            "Unreal Engine": {
                "duration": "5 months", "fee": "$549", "level": "Advanced",
                "prerequisites": "C++", "category": "Game Development"
            }
        }
        
        # User data file
        self.user_data_file = "user_enrollments.json"
        self.load_user_data()
        
        # Setup UI
        self.setup_ui()
        
        # Welcome message
        self.add_bot_message("🎓 Welcome to Programming Hub - Complete Course Management System!")
        self.add_bot_message("💻 We offer 35+ programming and technology courses!")
        self.add_bot_message("📚 You can join or disjoin any course from the menu below.\n")
        self.show_main_menu()
    
    def setup_ui(self):
        # Chat display area
        self.chat_area = scrolledtext.ScrolledText(
            self.root, wrap=tk.WORD, width=80, height=22,
            font=("Segoe UI", 10), bg='#2d2d3d', fg='#e4e4e4',
            bd=0, padx=10, pady=10
        )
        self.chat_area.pack(pady=10, padx=10, fill=tk.BOTH, expand=True)
        self.chat_area.config(state=tk.DISABLED)
        
        # Buttons frame
        self.buttons_frame = tk.Frame(self.root, bg='#1e1e2e')
        self.buttons_frame.pack(pady=10, padx=10, fill=tk.X)
        
        # Entry frame for custom input
        self.entry_frame = tk.Frame(self.root, bg='#1e1e2e')
        self.entry_frame.pack(pady=5, padx=10, fill=tk.X)
        
        self.user_entry = tk.Entry(
            self.entry_frame, font=("Segoe UI", 10), 
            bg='#3d3d4d', fg='#e4e4e4', bd=1, relief=tk.SOLID,
            insertbackground='white'
        )
        self.user_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        self.user_entry.bind("<Return>", self.send_message)
        
        self.send_btn = tk.Button(
            self.entry_frame, text="Send", command=self.send_message,
            bg='#4CAF50', fg='white', font=("Segoe UI", 10, "bold"),
            padx=20, pady=5, bd=0, cursor="hand2"
        )
        self.send_btn.pack(side=tk.RIGHT)
        
        # Status bar
        self.status_bar = tk.Label(
            self.root, text="✅ System Ready", bg='#1e1e2e', fg='#888',
            font=("Segoe UI", 8), anchor='w', padx=10
        )
        self.status_bar.pack(fill=tk.X, pady=(0, 5))
    
    def load_user_data(self):
        if os.path.exists(self.user_data_file):
            with open(self.user_data_file, 'r') as f:
                self.user_courses = json.load(f)
        else:
            self.user_courses = {}
    
    def save_user_data(self):
        with open(self.user_data_file, 'w') as f:
            json.dump(self.user_courses, f, indent=2)
        self.status_bar.config(text=f"✅ Data Saved - {datetime.now().strftime('%H:%M:%S')}")
    
    def add_bot_message(self, message):
        self.chat_area.config(state=tk.NORMAL)
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.chat_area.insert(tk.END, f"🤖 Bot [{timestamp}]: {message}\n\n")
        self.chat_area.see(tk.END)
        self.chat_area.config(state=tk.DISABLED)
    
    def add_user_message(self, message):
        self.chat_area.config(state=tk.NORMAL)
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.chat_area.insert(tk.END, f"👤 You [{timestamp}]: {message}\n\n")
        self.chat_area.see(tk.END)
        self.chat_area.config(state=tk.DISABLED)
    
    def clear_buttons(self):
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()
    
    def show_main_menu(self):
        self.clear_buttons()
        
        # Create main menu with category buttons
        categories = {
            "📊 AI & Data Science": self.show_ai_courses,
            "💻 Programming Languages": self.show_programming_courses,
            "🌐 Web Development": self.show_web_courses,
            "🗄️ Database": self.show_database_courses,
            "📱 Mobile Development": self.show_mobile_courses,
            "🎮 Game Development": self.show_game_courses,
            "📖 My Courses": self.show_my_courses,
            "❌ Disjoin Course": self.show_disjoin_menu,
            "ℹ️ Help": self.show_help
        }
        
        # Create buttons in grid layout
        row = 0
        col = 0
        for btn_text, command in categories.items():
            btn = tk.Button(
                self.buttons_frame, text=btn_text, command=command,
                bg='#3d3d4d', fg='#e4e4e4', font=("Segoe UI", 10, "bold"),
                padx=12, pady=8, bd=0, cursor="hand2", relief=tk.RAISED
            )
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="ew")
            col += 1
            if col > 2:
                col = 0
                row += 1
        
        self.buttons_frame.columnconfigure(0, weight=1)
        self.buttons_frame.columnconfigure(1, weight=1)
        self.buttons_frame.columnconfigure(2, weight=1)
        
        self.add_bot_message("🏠 Main Menu - Select a category to browse courses:")
    
    def show_courses_by_category(self, category, title):
        self.clear_buttons()
        
        # Create scrollable frame
        canvas = tk.Canvas(self.buttons_frame, bg='#1e1e2e', height=300)
        scrollbar = tk.Scrollbar(self.buttons_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#1e1e2e')
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Filter courses by category
        category_courses = {name: details for name, details in self.courses.items() 
                           if details['category'] == category}
        
        self.add_bot_message(f"📚 {title} - Available Courses:")
        
        for course_name, details in category_courses.items():
            status = "✓ Enrolled" if self.user_courses.get(course_name) else "Available"
            btn_text = f"{course_name}\n   📅 {details['duration']} | 💰 {details['fee']} | 📊 {details['level']} | {status}"
            
            btn = tk.Button(
                scrollable_frame, text=btn_text, 
                command=lambda c=course_name: self.join_course(c),
                bg='#4CAF50' if status == "Available" else '#7CB342',
                fg='white', font=("Segoe UI", 9), padx=10, pady=8,
                bd=0, cursor="hand2", wraplength=550, justify=tk.LEFT
            )
            btn.pack(fill=tk.X, pady=3, padx=5)
        
        scrollable_frame.update_idletasks()
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Back button
        back_btn = tk.Button(
            self.buttons_frame, text="◀ Back to Main Menu", 
            command=self.show_main_menu, bg='#607D8B', fg='white',
            font=("Segoe UI", 10), padx=15, pady=8, bd=0, cursor="hand2"
        )
        back_btn.pack(pady=5)
    
    def show_ai_courses(self):
        self.show_courses_by_category("AI & Data Science", "🤖 AI & Data Science")
    
    def show_programming_courses(self):
        self.show_courses_by_category("Programming Languages", "💻 Programming Languages")
    
    def show_web_courses(self):
        self.show_courses_by_category("Web Development", "🌐 Web Development")
    
    def show_database_courses(self):
        self.show_courses_by_category("Database", "🗄️ Database")
    
    def show_mobile_courses(self):
        self.show_courses_by_category("Mobile Development", "📱 Mobile Development")
    
    def show_game_courses(self):
        self.show_courses_by_category("Game Development", "🎮 Game Development")
    
    def join_course(self, course_name):
        if course_name in self.user_courses:
            self.add_bot_message(f"⚠️ You are already enrolled in '{course_name}'!")
        else:
            course_details = self.courses[course_name]
            self.user_courses[course_name] = {
                "joined_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "status": "active",
                "details": course_details,
                "progress": "0%"
            }
            self.save_user_data()
            self.add_bot_message(f"✅ SUCCESSFULLY JOINED: {course_name}!")
            self.add_bot_message(f"   📅 Duration: {course_details['duration']}")
            self.add_bot_message(f"   💰 Fee: {course_details['fee']}")
            self.add_bot_message(f"   📊 Level: {course_details['level']}")
            self.add_bot_message(f"   🔧 Prerequisites: {course_details['prerequisites']}")
            self.add_bot_message(f"   📚 Category: {course_details['category']}")
        
        # Refresh current view
        self.clear_buttons()
        self.show_main_menu()
    
    def show_disjoin_menu(self):
        if not self.user_courses:
            self.add_bot_message("❌ You haven't joined any courses yet!")
            self.add_bot_message("📚 Please join some courses first from the course categories.")
            self.show_main_menu()
            return
        
        self.clear_buttons()
        
        # Create scrollable frame for enrolled courses
        canvas = tk.Canvas(self.buttons_frame, bg='#1e1e2e', height=300)
        scrollbar = tk.Scrollbar(self.buttons_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='#1e1e2e')
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        self.add_bot_message("❌ Select a course to disjoin:")
        
        for course_name, info in self.user_courses.items():
            btn_text = f"❌ {course_name} (Joined: {info['joined_date']})"
            btn = tk.Button(
                scrollable_frame, text=btn_text, 
                command=lambda c=course_name: self.disjoin_course(c),
                bg='#FF5722', fg='white', font=("Segoe UI", 10),
                padx=10, pady=8, bd=0, cursor="hand2", wraplength=550
            )
            btn.pack(fill=tk.X, pady=3, padx=5)
        
        scrollable_frame.update_idletasks()
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Back button
        back_btn = tk.Button(
            self.buttons_frame, text="◀ Back to Main Menu", 
            command=self.show_main_menu, bg='#607D8B', fg='white',
            font=("Segoe UI", 10), padx=15, pady=8, bd=0, cursor="hand2"
        )
        back_btn.pack(pady=5)
    
    def disjoin_course(self, course_name):
        confirm = messagebox.askyesno("Confirm Disjoin", 
                                     f"Are you sure you want to disjoin from '{course_name}'?\n\n"
                                     f"This action cannot be undone!")
        if confirm:
            del self.user_courses[course_name]
            self.save_user_data()
            self.add_bot_message(f"🗑️ You have successfully disjoined from '{course_name}' course.")
            
            if not self.user_courses:
                self.show_main_menu()
            else:
                self.show_disjoin_menu()
    
    def show_my_courses(self):
        if not self.user_courses:
            self.add_bot_message("📭 You haven't joined any courses yet!")
            self.add_bot_message("🎯 Use the course categories above to enroll in your desired courses.")
        else:
            self.add_bot_message("=" * 50)
            self.add_bot_message("📖 YOUR ENROLLED COURSES")
            self.add_bot_message("=" * 50)
            
            total_fee = 0
            for idx, (course_name, info) in enumerate(self.user_courses.items(), 1):
                details = info['details']
                self.add_bot_message(f"\n{idx}. {course_name}")
                self.add_bot_message(f"   📅 Duration: {details['duration']}")
                self.add_bot_message(f"   💰 Fee: {details['fee']}")
                self.add_bot_message(f"   📊 Level: {details['level']}")
                self.add_bot_message(f"   📅 Joined: {info['joined_date']}")
                self.add_bot_message(f"   📈 Progress: {info['progress']}")
                
                # Extract numeric fee for total
                fee_amount = float(details['fee'].replace('$', ''))
                total_fee += fee_amount
            
            self.add_bot_message(f"\n{'='*50}")
            self.add_bot_message(f"💰 Total Investment: ${total_fee}")
            self.add_bot_message(f"📚 Total Courses: {len(self.user_courses)}")
            self.add_bot_message(f"🎯 Keep learning! Complete your courses to advance your career!")
        
        self.show_main_menu()
    
    def show_help(self):
        help_text = """
╔══════════════════════════════════════════════════════════╗
║                    📚 HELP & COMMANDS                    ║
╚══════════════════════════════════════════════════════════╝

🔹 Available Course Categories:
   • AI & Data Science (3 courses)
   • Programming Languages (13 courses)
   • Web Development (9 courses)
   • Database (3 courses)
   • Mobile Development (4 courses)
   • Game Development (2 courses)
   Total: 35+ Courses!

🔹 How to Use:
   1. Click on any category button to browse courses
   2. Click "Join" button on any course to enroll
   3. View your enrolled courses in "My Courses"
   4. Use "Disjoin Course" to leave a course
   5. Type commands directly in chat

🔹 Text Commands:
   • "help" - Show this help menu
   • "my courses" - View your enrolled courses
   • "menu" - Return to main menu
   • "disjoin" - Go to disjoin menu
   • "exit" - Close the application

🔹 Course Details Display:
   • Duration: Course length in months
   • Fee: Course price in USD
   • Level: Beginner/Intermediate/Advanced
   • Prerequisites: Required prior knowledge

🔹 Support:
   For any issues, contact: support@programminghub.com

💡 Pro Tip: Complete courses to earn certificates and boost your career!
        """
        self.add_bot_message(help_text)
        self.show_main_menu()
    
    def send_message(self, event=None):
        user_input = self.user_entry.get().strip().lower()
        if not user_input:
            return
        
        self.add_user_message(user_input)
        self.user_entry.delete(0, tk.END)
        
        # Process commands
        if user_input in ["help", "?"]:
            self.show_help()
        elif user_input in ["my courses", "mycourse", "enrolled", "myc"]:
            self.show_my_courses()
        elif user_input in ["menu", "main menu", "back", "home"]:
            self.show_main_menu()
            self.add_bot_message("🏠 Returned to main menu!")
        elif user_input in ["disjoin", "leave", "quit course", "disjoin course"]:
            self.show_disjoin_menu()
        elif user_input in ["exit", "quit", "bye", "close"]:
            self.add_bot_message("👋 Thank you for using Programming Hub!")
            self.add_bot_message("🎓 Keep learning and growing! Goodbye!")
            self.root.after(1500, self.root.quit)
        elif user_input in ["ai", "data science", "machine learning"]:
            self.show_ai_courses()
        elif user_input in ["programming", "languages", "coding"]:
            self.show_programming_courses()
        elif user_input in ["web", "web dev", "frontend", "backend"]:
            self.show_web_courses()
        elif any(course.lower() == user_input for course in self.courses):
            # Direct course name match
            matched_course = next(course for course in self.courses if course.lower() == user_input)
            self.join_course(matched_course)
        else:
            self.add_bot_message("❓ I didn't understand that command.")
            self.add_bot_message("💡 Try: 'help' to see all available commands, or use the category buttons above.")

def main():
    root = tk.Tk()
    app = ProgrammingCourseChatbot(root)
    root.mainloop()

if __name__ == "__main__":
    main()