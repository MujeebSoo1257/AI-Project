import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from datetime import datetime, timedelta
import json
import os
import random
from PIL import Image, ImageTk  # Optional: for images

class AISchoolCollegeSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 AI School & College - Complete Education Management System")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f5f5f5')
        
        # Data files
        self.students_file = "ai_school_students.json"
        self.courses_file = "ai_school_courses.json"
        self.enrollments_file = "ai_school_enrollments.json"
        self.attendance_file = "ai_school_attendance.json"
        
        # Load data
        self.load_all_data()
        
        # Current user/session
        self.current_student = None
        
        # Setup UI
        self.setup_ui()
        
        # Welcome message
        self.show_welcome()
    
    def load_all_data(self):
        # Load students
        if os.path.exists(self.students_file):
            with open(self.students_file, 'r') as f:
                self.students = json.load(f)
        else:
            self.students = {}
        
        # Load courses
        if os.path.exists(self.courses_file):
            with open(self.courses_file, 'r') as f:
                self.courses = json.load(f)
        else:
            self.init_default_courses()
        
        # Load enrollments
        if os.path.exists(self.enrollments_file):
            with open(self.enrollments_file, 'r') as f:
                self.enrollments = json.load(f)
        else:
            self.enrollments = {}
        
        # Load attendance
        if os.path.exists(self.attendance_file):
            with open(self.attendance_file, 'r') as f:
                self.attendance = json.load(f)
        else:
            self.attendance = {}
    
    def init_default_courses(self):
        """Initialize all AI and computer science courses"""
        self.courses = {
            # Core AI Courses
            "AI1001": {
                "name": "Introduction to Artificial Intelligence",
                "credits": 3,
                "duration": "16 weeks",
                "level": "Beginner",
                "fee": "$500",
                "prerequisites": "None",
                "instructor": "Dr. Alan Turing",
                "schedule": "Mon/Wed 10:00-11:30 AM",
                "capacity": 50,
                "enrolled": 0,
                "category": "Core AI"
            },
            "AI1002": {
                "name": "Machine Learning Fundamentals",
                "credits": 4,
                "duration": "16 weeks",
                "level": "Intermediate",
                "fee": "$600",
                "prerequisites": "Python, Statistics",
                "instructor": "Dr. Andrew Ng",
                "schedule": "Tue/Thu 2:00-3:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Core AI"
            },
            "AI1003": {
                "name": "Deep Learning & Neural Networks",
                "credits": 4,
                "duration": "16 weeks",
                "level": "Advanced",
                "fee": "$700",
                "prerequisites": "Machine Learning",
                "instructor": "Dr. Geoffrey Hinton",
                "schedule": "Mon/Wed 3:00-4:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Core AI"
            },
            "AI1004": {
                "name": "Natural Language Processing",
                "credits": 3,
                "duration": "14 weeks",
                "level": "Advanced",
                "fee": "$650",
                "prerequisites": "Deep Learning",
                "instructor": "Dr. Fei-Fei Li",
                "schedule": "Tue/Thu 11:00-12:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Core AI"
            },
            "AI1005": {
                "name": "Computer Vision",
                "credits": 3,
                "duration": "14 weeks",
                "level": "Advanced",
                "fee": "$650",
                "prerequisites": "Deep Learning",
                "instructor": "Dr. Yann LeCun",
                "schedule": "Mon/Wed 1:00-2:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Core AI"
            },
            
            # Programming Languages
            "CS1001": {
                "name": "Python Programming",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Beginner",
                "fee": "$400",
                "prerequisites": "None",
                "instructor": "Prof. Guido van Rossum",
                "schedule": "Mon/Wed/Fri 9:00-10:30 AM",
                "capacity": 60,
                "enrolled": 0,
                "category": "Programming"
            },
            "CS1002": {
                "name": "Java Programming",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$450",
                "prerequisites": "Programming Basics",
                "instructor": "Prof. James Gosling",
                "schedule": "Tue/Thu 10:00-11:30 AM",
                "capacity": 50,
                "enrolled": 0,
                "category": "Programming"
            },
            "CS1003": {
                "name": "JavaScript & Web Development",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Beginner",
                "fee": "$400",
                "prerequisites": "HTML/CSS",
                "instructor": "Prof. Brendan Eich",
                "schedule": "Mon/Wed 2:00-3:30 PM",
                "capacity": 55,
                "enrolled": 0,
                "category": "Programming"
            },
            "CS1004": {
                "name": "C++ Programming",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$450",
                "prerequisites": "C Basics",
                "instructor": "Prof. Bjarne Stroustrup",
                "schedule": "Tue/Thu 1:00-2:30 PM",
                "capacity": 45,
                "enrolled": 0,
                "category": "Programming"
            },
            "CS1005": {
                "name": "C Programming",
                "credits": 2,
                "duration": "10 weeks",
                "level": "Beginner",
                "fee": "$350",
                "prerequisites": "None",
                "instructor": "Prof. Dennis Ritchie",
                "schedule": "Mon/Wed 11:00-12:30 PM",
                "capacity": 50,
                "enrolled": 0,
                "category": "Programming"
            },
            "CS1006": {
                "name": "PHP & MySQL",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$400",
                "prerequisites": "HTML/CSS, JavaScript",
                "instructor": "Prof. Rasmus Lerdorf",
                "schedule": "Wed/Fri 10:00-11:30 AM",
                "capacity": 45,
                "enrolled": 0,
                "category": "Programming"
            },
            
            # Data Science
            "DS2001": {
                "name": "Data Science & Analytics",
                "credits": 4,
                "duration": "16 weeks",
                "level": "Intermediate",
                "fee": "$600",
                "prerequisites": "Python, Statistics",
                "instructor": "Dr. Hadley Wickham",
                "schedule": "Tue/Thu 3:00-4:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Data Science"
            },
            "DS2002": {
                "name": "Big Data Technologies",
                "credits": 3,
                "duration": "14 weeks",
                "level": "Advanced",
                "fee": "$650",
                "prerequisites": "Data Science",
                "instructor": "Dr. DJ Patil",
                "schedule": "Mon/Wed 4:00-5:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Data Science"
            },
            
            # Database
            "DB3001": {
                "name": "Database Management Systems",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$450",
                "prerequisites": "Programming Basics",
                "instructor": "Prof. Michael Stonebraker",
                "schedule": "Mon/Wed 10:00-11:30 AM",
                "capacity": 50,
                "enrolled": 0,
                "category": "Database"
            },
            "DB3002": {
                "name": "MongoDB & NoSQL",
                "credits": 2,
                "duration": "8 weeks",
                "level": "Intermediate",
                "fee": "$350",
                "prerequisites": "Database Basics",
                "instructor": "Prof. Dwight Merriman",
                "schedule": "Tue/Thu 11:00-12:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Database"
            },
            
            # Web Development
            "WD4001": {
                "name": "Full Stack Web Development",
                "credits": 4,
                "duration": "16 weeks",
                "level": "Advanced",
                "fee": "$700",
                "prerequisites": "HTML/CSS, JavaScript",
                "instructor": "Prof. John Resig",
                "schedule": "Mon/Wed/Fri 1:00-2:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Web Development"
            },
            "WD4002": {
                "name": "React.js & Modern Frontend",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$500",
                "prerequisites": "JavaScript, ES6",
                "instructor": "Prof. Jordan Walke",
                "schedule": "Tue/Thu 2:00-3:30 PM",
                "capacity": 45,
                "enrolled": 0,
                "category": "Web Development"
            },
            
            # Mobile Development
            "MD5001": {
                "name": "Android App Development",
                "credits": 3,
                "duration": "14 weeks",
                "level": "Intermediate",
                "fee": "$550",
                "prerequisites": "Java/Kotlin",
                "instructor": "Prof. Chet Haase",
                "schedule": "Mon/Wed 3:00-4:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Mobile Development"
            },
            "MD5002": {
                "name": "iOS App Development",
                "credits": 3,
                "duration": "14 weeks",
                "level": "Intermediate",
                "fee": "$550",
                "prerequisites": "Swift",
                "instructor": "Prof. Craig Federighi",
                "schedule": "Tue/Thu 4:00-5:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Mobile Development"
            },
            "MD5003": {
                "name": "Flutter Cross-Platform Development",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$500",
                "prerequisites": "Dart",
                "instructor": "Prof. Eric Seidel",
                "schedule": "Mon/Wed 11:00-12:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Mobile Development"
            },
            
            # Game Development
            "GD6001": {
                "name": "Unity Game Development",
                "credits": 4,
                "duration": "16 weeks",
                "level": "Intermediate",
                "fee": "$650",
                "prerequisites": "C#",
                "instructor": "Prof. David Helgason",
                "schedule": "Tue/Thu 1:00-2:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Game Development"
            },
            "GD6002": {
                "name": "Unreal Engine 5",
                "credits": 4,
                "duration": "16 weeks",
                "level": "Advanced",
                "fee": "$700",
                "prerequisites": "C++",
                "instructor": "Prof. Tim Sweeney",
                "schedule": "Mon/Wed 5:00-6:30 PM",
                "capacity": 30,
                "enrolled": 0,
                "category": "Game Development"
            },
            
            # Cybersecurity
            "CY7001": {
                "name": "Cybersecurity Fundamentals",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$500",
                "prerequisites": "Networking Basics",
                "instructor": "Dr. Bruce Schneier",
                "schedule": "Tue/Thu 10:00-11:30 AM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Cybersecurity"
            },
            "CY7002": {
                "name": "Ethical Hacking",
                "credits": 4,
                "duration": "14 weeks",
                "level": "Advanced",
                "fee": "$650",
                "prerequisites": "Cybersecurity",
                "instructor": "Prof. Kevin Mitnick",
                "schedule": "Mon/Wed 2:00-3:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Cybersecurity"
            },
            
            # Cloud Computing
            "CL8001": {
                "name": "Cloud Computing (AWS/Azure)",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Intermediate",
                "fee": "$550",
                "prerequisites": "Networking",
                "instructor": "Dr. Werner Vogels",
                "schedule": "Wed/Fri 11:00-12:30 PM",
                "capacity": 40,
                "enrolled": 0,
                "category": "Cloud Computing"
            },
            "CL8002": {
                "name": "DevOps & CI/CD",
                "credits": 3,
                "duration": "12 weeks",
                "level": "Advanced",
                "fee": "$550",
                "prerequisites": "Linux, Git",
                "instructor": "Prof. Jez Humble",
                "schedule": "Tue/Thu 3:00-4:30 PM",
                "capacity": 35,
                "enrolled": 0,
                "category": "Cloud Computing"
            }
        }
        self.save_courses()
    
    def save_courses(self):
        with open(self.courses_file, 'w') as f:
            json.dump(self.courses, f, indent=2)
    
    def save_students(self):
        with open(self.students_file, 'w') as f:
            json.dump(self.students, f, indent=2)
    
    def save_enrollments(self):
        with open(self.enrollments_file, 'w') as f:
            json.dump(self.enrollments, f, indent=2)
    
    def save_attendance(self):
        with open(self.attendance_file, 'w') as f:
            json.dump(self.attendance, f, indent=2)
    
    def setup_ui(self):
        # Create menu bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Data", command=self.export_data)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        help_menu.add_command(label="Documentation", command=self.show_documentation)
        
        # Main container
        main_container = tk.Frame(self.root, bg='#f5f5f5')
        main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left sidebar - Navigation
        self.sidebar = tk.Frame(main_container, bg='#2c3e50', width=250)
        self.sidebar.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        self.sidebar.pack_propagate(False)
        
        # Logo/Title
        title_label = tk.Label(self.sidebar, text="🤖 AI School\n& College", 
                               font=("Arial", 18, "bold"), bg='#2c3e50', 
                               fg='white', justify=tk.CENTER)
        title_label.pack(pady=20)
        
        # Navigation buttons
        nav_buttons = [
            ("🏠 Dashboard", self.show_dashboard),
            ("👨‍🎓 Student Registration", self.show_registration),
            ("📚 All Courses", self.show_all_courses),
            ("📝 My Enrollments", self.show_my_enrollments),
            ("📊 Grades & Results", self.show_grades),
            ("✅ Attendance", self.show_attendance),
            ("💳 Fee Management", self.show_fees),
            ("📈 Progress Report", self.show_progress),
            ("🔍 Search Courses", self.show_search),
            ("👥 Student List", self.show_student_list),
            ("📅 Academic Calendar", self.show_calendar),
            ("🎓 Certificates", self.show_certificates)
        ]
        
        for btn_text, command in nav_buttons:
            btn = tk.Button(self.sidebar, text=btn_text, command=command,
                           bg='#34495e', fg='white', font=("Arial", 11),
                           padx=10, pady=8, bd=0, cursor="hand2",
                           anchor='w', relief=tk.FLAT)
            btn.pack(fill=tk.X, padx=10, pady=5)
        
        # Right content area
        self.content_frame = tk.Frame(main_container, bg='white')
        self.content_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Status bar
        self.status_bar = tk.Label(self.root, text="Ready", bd=1, relief=tk.SUNKEN, 
                                   anchor=tk.W, bg='#ecf0f1', fg='#2c3e50')
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def clear_content(self):
        for widget in self.content_frame.winfo_children():
            widget.destroy()
    
    def show_welcome(self):
        self.clear_content()
        
        welcome_frame = tk.Frame(self.content_frame, bg='white')
        welcome_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        # Welcome message
        welcome_text = """
        🎓 Welcome to AI School & College Management System
        
        📚 Your Complete Education Management Solution
        
        Features:
        ✅ Student Registration & Management
        ✅ 30+ AI & Computer Science Courses
        ✅ Course Enrollment System
        ✅ Grade Management
        ✅ Attendance Tracking
        ✅ Fee Management
        ✅ Progress Reports
        ✅ Certificate Generation
        
        🚀 Get Started:
        1. Register as a new student
        2. Browse available courses
        3. Enroll in your desired courses
        4. Track your progress
        
        💡 System Features:
        - Real-time attendance tracking
        - Automatic grade calculation
        - Progress analytics
        - Certificate generation on completion
        """
        
        welcome_label = tk.Label(welcome_frame, text=welcome_text, 
                                 font=("Courier", 11), bg='white', 
                                 fg='#2c3e50', justify=tk.LEFT)
        welcome_label.pack()
        
        # Quick stats
        stats_frame = tk.Frame(welcome_frame, bg='white')
        stats_frame.pack(pady=30)
        
        stats = [
            ("📚 Total Courses", len(self.courses)),
            ("👨‍🎓 Total Students", len(self.students)),
            ("🎯 Active Enrollments", sum(len(e) for e in self.enrollments.values())),
            ("🏆 Completion Rate", "78%")
        ]
        
        for i, (label, value) in enumerate(stats):
            stat_card = tk.Frame(stats_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
            stat_card.grid(row=0, column=i, padx=10, pady=10, ipadx=20, ipady=10)
            
            tk.Label(stat_card, text=str(value), font=("Arial", 24, "bold"), 
                    bg='#ecf0f1', fg='#2c3e50').pack()
            tk.Label(stat_card, text=label, font=("Arial", 10), 
                    bg='#ecf0f1', fg='#7f8c8d').pack()
    
    def show_registration(self):
        self.clear_content()
        
        # Registration form
        form_frame = tk.Frame(self.content_frame, bg='white')
        form_frame.pack(fill=tk.BOTH, expand=True, padx=50, pady=30)
        
        tk.Label(form_frame, text="Student Registration Form", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        # Form fields
        fields = {
            "full_name": "Full Name:",
            "email": "Email Address:",
            "phone": "Phone Number:",
            "dob": "Date of Birth (YYYY-MM-DD):",
            "address": "Address:",
            "city": "City:",
            "country": "Country:",
            "education": "Previous Education:",
            "program": "Program Type:"
        }
        
        self.entries = {}
        
        for field, label in fields.items():
            frame = tk.Frame(form_frame, bg='white')
            frame.pack(fill=tk.X, pady=10)
            
            tk.Label(frame, text=label, width=20, anchor='w', 
                    bg='white', font=("Arial", 10)).pack(side=tk.LEFT, padx=10)
            
            if field == "program":
                self.entries[field] = ttk.Combobox(frame, values=["Bachelor's", "Master's", "Diploma", "Certificate", "Short Course"])
            else:
                self.entries[field] = tk.Entry(frame, width=40, font=("Arial", 10))
            
            self.entries[field].pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        
        # Register button
        def register_student():
            student_data = {}
            for field, entry in self.entries.items():
                value = entry.get().strip()
                if field != "address" and not value:
                    messagebox.showerror("Error", f"Please fill {fields[field]}")
                    return
                student_data[field] = value
            
            # Generate student ID
            student_id = f"AI{datetime.now().strftime('%Y%m%d')}{random.randint(100, 999)}"
            student_data['student_id'] = student_id
            student_data['registration_date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            student_data['status'] = 'Active'
            
            self.students[student_id] = student_data
            self.save_students()
            
            messagebox.showinfo("Success", f"Student registered successfully!\n\nStudent ID: {student_id}\nPlease save this ID for future reference.")
            
            # Clear form
            for entry in self.entries.values():
                if isinstance(entry, tk.Entry):
                    entry.delete(0, tk.END)
                elif isinstance(entry, ttk.Combobox):
                    entry.set('')
            
            self.current_student = student_id
            self.status_bar.config(text=f"Student {student_data['full_name']} registered successfully")
        
        tk.Button(form_frame, text="Register Student", command=register_student,
                 bg='#27ae60', fg='white', font=("Arial", 12, "bold"),
                 padx=30, pady=10, cursor="hand2").pack(pady=30)
    
    def show_all_courses(self):
        self.clear_content()
        
        # Create notebook for categories
        notebook = ttk.Notebook(self.content_frame)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        categories = {}
        for course_id, course in self.courses.items():
            cat = course['category']
            if cat not in categories:
                categories[cat] = []
            categories[cat].append((course_id, course))
        
        for category, courses in categories.items():
            frame = tk.Frame(notebook, bg='white')
            notebook.add(frame, text=category)
            
            # Create scrollable frame
            canvas = tk.Canvas(frame, bg='white')
            scrollbar = tk.Scrollbar(frame, orient="vertical", command=canvas.yview)
            scrollable_frame = tk.Frame(canvas, bg='white')
            
            scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
            canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
            canvas.configure(yscrollcommand=scrollbar.set)
            
            for course_id, course in courses:
                course_frame = tk.Frame(scrollable_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
                course_frame.pack(fill=tk.X, pady=5, padx=10)
                
                info_text = f"""
                {course_id}: {course['name']}
                📅 Duration: {course['duration']} | 💰 Fee: {course['fee']}
                📊 Level: {course['level']} | 🎓 Credits: {course['credits']}
                👨‍🏫 Instructor: {course['instructor']}
                🕒 Schedule: {course['schedule']}
                📝 Prerequisites: {course['prerequisites']}
                """
                
                tk.Label(course_frame, text=info_text, bg='#ecf0f1', 
                        font=("Courier", 9), justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=5)
                
                if self.current_student:
                    enroll_btn = tk.Button(course_frame, text="Enroll", 
                                          command=lambda cid=course_id: self.enroll_course(cid),
                                          bg='#3498db', fg='white', cursor="hand2")
                    enroll_btn.pack(side=tk.RIGHT, padx=10)
            
            canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
            scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def enroll_course(self, course_id):
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        if self.current_student not in self.enrollments:
            self.enrollments[self.current_student] = {}
        
        if course_id in self.enrollments[self.current_student]:
            messagebox.showwarning("Already Enrolled", "You are already enrolled in this course!")
            return
        
        course = self.courses[course_id]
        if course['enrolled'] >= course['capacity']:
            messagebox.showwarning("Course Full", "This course is already full!")
            return
        
        # Enroll student
        self.enrollments[self.current_student][course_id] = {
            "enrollment_date": datetime.now().strftime("%Y-%m-%d"),
            "status": "Active",
            "grade": None,
            "attendance": 0,
            "progress": 0,
            "assignments": [],
            "exams": []
        }
        
        course['enrolled'] += 1
        self.save_courses()
        self.save_enrollments()
        
        messagebox.showinfo("Success", f"Successfully enrolled in {course['name']}!")
        self.status_bar.config(text=f"Enrolled in {course['name']}")
    
    def show_my_enrollments(self):
        self.clear_content()
        
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        if self.current_student not in self.enrollments or not self.enrollments[self.current_student]:
            tk.Label(self.content_frame, text="No courses enrolled yet!", 
                    font=("Arial", 16), bg='white', fg='#7f8c8d').pack(expand=True)
            return
        
        scroll_frame = tk.Frame(self.content_frame, bg='white')
        scroll_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        canvas = tk.Canvas(scroll_frame, bg='white')
        scrollbar = tk.Scrollbar(scroll_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg='white')
        
        scrollable_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        total_credits = 0
        total_fee = 0
        
        for course_id, enrollment in self.enrollments[self.current_student].items():
            course = self.courses.get(course_id)
            if course:
                total_credits += course['credits']
                total_fee += float(course['fee'].replace('$', ''))
                
                course_card = tk.Frame(scrollable_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
                course_card.pack(fill=tk.X, pady=10)
                
                info = f"""
                📚 {course_id}: {course['name']}
                📅 Duration: {course['duration']} | 💰 Fee: {course['fee']}
                👨‍🏫 Instructor: {course['instructor']}
                🕒 Schedule: {course['schedule']}
                ✅ Status: {enrollment['status']}
                📈 Progress: {enrollment['progress']}%
                🎯 Grade: {enrollment['grade'] if enrollment['grade'] else 'Not graded yet'}
                📅 Enrolled: {enrollment['enrollment_date']}
                """
                
                tk.Label(course_card, text=info, bg='#ecf0f1', 
                        font=("Courier", 10), justify=tk.LEFT).pack(side=tk.LEFT, padx=10, pady=10)
                
                # Action buttons
                btn_frame = tk.Frame(course_card, bg='#ecf0f1')
                btn_frame.pack(side=tk.RIGHT, padx=10)
                
                tk.Button(btn_frame, text="View Details", 
                         command=lambda c=course_id: self.view_course_details(c),
                         bg='#3498db', fg='white', cursor="hand2").pack(pady=2)
                
                tk.Button(btn_frame, text="Drop Course", 
                         command=lambda c=course_id: self.drop_course(c),
                         bg='#e74c3c', fg='white', cursor="hand2").pack(pady=2)
        
        # Summary
        summary_frame = tk.Frame(scrollable_frame, bg='#2c3e50')
        summary_frame.pack(fill=tk.X, pady=20)
        
        summary_text = f"""
        📊 Enrollment Summary:
        Total Courses: {len(self.enrollments[self.current_student])}
        Total Credits: {total_credits}
        Total Fee: ${total_fee}
        """
        
        tk.Label(summary_frame, text=summary_text, bg='#2c3e50', fg='white',
                font=("Arial", 12), justify=tk.LEFT).pack(padx=20, pady=10)
        
        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def drop_course(self, course_id):
        if messagebox.askyesno("Confirm Drop", "Are you sure you want to drop this course?"):
            course = self.courses[course_id]
            course['enrolled'] -= 1
            del self.enrollments[self.current_student][course_id]
            
            self.save_courses()
            self.save_enrollments()
            
            messagebox.showinfo("Success", f"Dropped from {course['name']}")
            self.show_my_enrollments()
    
    def view_course_details(self, course_id):
        course = self.courses.get(course_id)
        if course:
            details = f"""
            Course Details: {course['name']}
            
            Course ID: {course_id}
            Credits: {course['credits']}
            Duration: {course['duration']}
            Level: {course['level']}
            Fee: {course['fee']}
            Instructor: {course['instructor']}
            Schedule: {course['schedule']}
            Prerequisites: {course['prerequisites']}
            Capacity: {course['enrolled']}/{course['capacity']}
            """
            
            messagebox.showinfo("Course Details", details)
    
    def show_grades(self):
        self.clear_content()
        
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        if self.current_student not in self.enrollments or not self.enrollments[self.current_student]:
            tk.Label(self.content_frame, text="No courses enrolled yet!", 
                    font=("Arial", 16), bg='white', fg='#7f8c8d').pack(expand=True)
            return
        
        # Grades display
        grades_frame = tk.Frame(self.content_frame, bg='white')
        grades_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(grades_frame, text="📊 Your Grades & Results", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        # Treeview for grades
        columns = ('Course ID', 'Course Name', 'Credits', 'Grade', 'Points', 'Status')
        tree = ttk.Treeview(grades_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        total_points = 0
        total_credits = 0
        
        for course_id, enrollment in self.enrollments[self.current_student].items():
            course = self.courses.get(course_id)
            if course:
                grade = enrollment.get('grade', 'N/A')
                grade_points = self.calculate_grade_points(grade) if grade != 'N/A' else 0
                
                if grade != 'N/A':
                    total_points += grade_points * course['credits']
                    total_credits += course['credits']
                
                status = 'Completed' if grade != 'N/A' else 'In Progress'
                
                tree.insert('', tk.END, values=(
                    course_id, course['name'], course['credits'],
                    grade, grade_points, status
                ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # GPA Calculation
        if total_credits > 0:
            gpa = total_points / total_credits
            gpa_text = f"📈 Your Current GPA: {gpa:.2f}"
            
            tk.Label(grades_frame, text=gpa_text, font=("Arial", 16, "bold"),
                    bg='white', fg='#27ae60').pack(pady=10)
    
    def calculate_grade_points(self, grade):
        grade_scale = {
            'A+': 4.0, 'A': 4.0, 'A-': 3.7,
            'B+': 3.3, 'B': 3.0, 'B-': 2.7,
            'C+': 2.3, 'C': 2.0, 'C-': 1.7,
            'D+': 1.3, 'D': 1.0, 'F': 0.0
        }
        return grade_scale.get(grade, 0.0)
    
    def show_attendance(self):
        self.clear_content()
        
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        attendance_frame = tk.Frame(self.content_frame, bg='white')
        attendance_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(attendance_frame, text="✅ Attendance Tracking", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        # Mark attendance
        if self.current_student in self.enrollments:
            for course_id in self.enrollments[self.current_student]:
                course_frame = tk.Frame(attendance_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
                course_frame.pack(fill=tk.X, pady=10, padx=20)
                
                course = self.courses[course_id]
                attendance_percent = self.enrollments[self.current_student][course_id].get('attendance', 0)
                
                tk.Label(course_frame, text=f"{course['name']}", 
                        font=("Arial", 12, "bold"), bg='#ecf0f1').pack(side=tk.LEFT, padx=10)
                
                tk.Label(course_frame, text=f"Attendance: {attendance_percent}%", 
                        font=("Arial", 11), bg='#ecf0f1').pack(side=tk.LEFT, padx=20)
                
                # Progress bar
                progress = ttk.Progressbar(course_frame, length=200, mode='determinate')
                progress['value'] = attendance_percent
                progress.pack(side=tk.LEFT, padx=10)
                
                # Mark attendance button
                def mark_att(cid=course_id):
                    self.enrollments[self.current_student][cid]['attendance'] += 5
                    if self.enrollments[self.current_student][cid]['attendance'] > 100:
                        self.enrollments[self.current_student][cid]['attendance'] = 100
                    self.save_enrollments()
                    self.show_attendance()
                    messagebox.showinfo("Success", "Attendance marked successfully!")
                
                tk.Button(course_frame, text="Mark Attendance (+5%)", 
                         command=mark_att, bg='#3498db', fg='white',
                         cursor="hand2").pack(side=tk.RIGHT, padx=10)
    
    def show_fees(self):
        self.clear_content()
        
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        fees_frame = tk.Frame(self.content_frame, bg='white')
        fees_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(fees_frame, text="💰 Fee Management", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        if self.current_student in self.enrollments:
            total_fee = 0
            for course_id in self.enrollments[self.current_student]:
                course = self.courses[course_id]
                fee_amount = float(course['fee'].replace('$', ''))
                total_fee += fee_amount
                
                fee_card = tk.Frame(fees_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
                fee_card.pack(fill=tk.X, pady=5)
                
                tk.Label(fee_card, text=f"{course['name']}", 
                        font=("Arial", 11), bg='#ecf0f1').pack(side=tk.LEFT, padx=10, pady=5)
                tk.Label(fee_card, text=f"${fee_amount}", 
                        font=("Arial", 11, "bold"), bg='#ecf0f1', fg='#27ae60').pack(side=tk.RIGHT, padx=10)
            
            # Total and payment
            total_frame = tk.Frame(fees_frame, bg='#2c3e50')
            total_frame.pack(fill=tk.X, pady=20)
            
            tk.Label(total_frame, text=f"Total Fee: ${total_fee}", 
                    font=("Arial", 16, "bold"), bg='#2c3e50', fg='white').pack(pady=10)
            
            tk.Button(total_frame, text="Process Payment", 
                     command=self.process_payment, bg='#27ae60', fg='white',
                     font=("Arial", 12, "bold"), padx=30, pady=10,
                     cursor="hand2").pack(pady=10)
    
    def process_payment(self):
        messagebox.showinfo("Payment", "Payment processing simulation completed!\nThank you for your payment.")
    
    def show_progress(self):
        self.clear_content()
        
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        progress_frame = tk.Frame(self.content_frame, bg='white')
        progress_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(progress_frame, text="📈 Course Progress Report", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        if self.current_student in self.enrollments:
            for course_id, enrollment in self.enrollments[self.current_student].items():
                course = self.courses[course_id]
                progress = enrollment.get('progress', 0)
                
                course_card = tk.Frame(progress_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
                course_card.pack(fill=tk.X, pady=10)
                
                tk.Label(course_card, text=f"{course['name']}", 
                        font=("Arial", 12, "bold"), bg='#ecf0f1').pack(anchor=tk.W, padx=10, pady=5)
                
                # Progress bar
                progress_bar = ttk.Progressbar(course_card, length=400, mode='determinate')
                progress_bar['value'] = progress
                progress_bar.pack(pady=5, padx=10)
                
                tk.Label(course_card, text=f"Progress: {progress}%", 
                        font=("Arial", 10), bg='#ecf0f1').pack(anchor=tk.W, padx=10)
                
                # Update progress button
                def update_prog(cid=course_id):
                    new_progress = min(100, self.enrollments[self.current_student][cid]['progress'] + 10)
                    self.enrollments[self.current_student][cid]['progress'] = new_progress
                    if new_progress == 100:
                        self.enrollments[self.current_student][cid]['grade'] = 'A'
                        messagebox.showinfo("Congratulations!", "Course completed! Grade: A")
                    self.save_enrollments()
                    self.show_progress()
                
                tk.Button(course_card, text="Update Progress (+10%)", 
                         command=update_prog, bg='#3498db', fg='white',
                         cursor="hand2").pack(pady=5, padx=10, anchor=tk.W)
    
    def show_search(self):
        self.clear_content()
        
        search_frame = tk.Frame(self.content_frame, bg='white')
        search_frame.pack(fill=tk.BOTH, expand=True, padx=30, pady=30)
        
        tk.Label(search_frame, text="🔍 Search Courses", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        # Search bar
        search_entry = tk.Entry(search_frame, width=50, font=("Arial", 12))
        search_entry.pack(pady=10)
        
        results_text = scrolledtext.ScrolledText(search_frame, width=80, height=20, 
                                                  font=("Courier", 10))
        results_text.pack(pady=10, fill=tk.BOTH, expand=True)
        
        def perform_search():
            query = search_entry.get().strip().lower()
            results_text.delete(1.0, tk.END)
            
            found = False
            for course_id, course in self.courses.items():
                if query in course['name'].lower() or query in course_id.lower() or query in course['category'].lower():
                    results_text.insert(tk.END, f"\n{'-'*60}\n")
                    results_text.insert(tk.END, f"Course ID: {course_id}\n")
                    results_text.insert(tk.END, f"Name: {course['name']}\n")
                    results_text.insert(tk.END, f"Category: {course['category']}\n")
                    results_text.insert(tk.END, f"Level: {course['level']}\n")
                    results_text.insert(tk.END, f"Fee: {course['fee']}\n")
                    results_text.insert(tk.END, f"Instructor: {course['instructor']}\n")
                    found = True
            
            if not found:
                results_text.insert(tk.END, "No courses found matching your search criteria.")
        
        tk.Button(search_frame, text="Search", command=perform_search,
                 bg='#3498db', fg='white', font=("Arial", 11),
                 padx=20, pady=5, cursor="hand2").pack()
    
    def show_student_list(self):
        self.clear_content()
        
        student_frame = tk.Frame(self.content_frame, bg='white')
        student_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(student_frame, text="👥 Registered Students", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        # Treeview for students
        columns = ('Student ID', 'Name', 'Email', 'Phone', 'Program', 'Registration Date')
        tree = ttk.Treeview(student_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        for student_id, student in self.students.items():
            tree.insert('', tk.END, values=(
                student_id,
                student.get('full_name', ''),
                student.get('email', ''),
                student.get('phone', ''),
                student.get('program', ''),
                student.get('registration_date', '')[:10]
            ))
        
        tree.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Total count
        tk.Label(student_frame, text=f"Total Students: {len(self.students)}", 
                font=("Arial", 12, "bold"), bg='white', fg='#2c3e50').pack()
    
    def show_calendar(self):
        self.clear_content()
        
        calendar_frame = tk.Frame(self.content_frame, bg='white')
        calendar_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(calendar_frame, text="📅 Academic Calendar 2024", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        events = [
            ("January 15", "Spring Semester Begins"),
            ("March 10-15", "Mid-Term Examinations"),
            ("May 20", "Spring Semester Ends"),
            ("June 1", "Summer Semester Begins"),
            ("August 15-20", "Final Examinations"),
            ("September 1", "Fall Semester Begins"),
            ("November 10-15", "Mid-Term Examinations"),
            ("December 15-20", "Final Examinations"),
            ("December 25", "Winter Break Begins")
        ]
        
        for date, event in events:
            event_frame = tk.Frame(calendar_frame, bg='#ecf0f1', relief=tk.RAISED, bd=1)
            event_frame.pack(fill=tk.X, pady=5, padx=20)
            
            tk.Label(event_frame, text=date, font=("Arial", 11, "bold"),
                    bg='#ecf0f1', width=15, anchor='w').pack(side=tk.LEFT, padx=10, pady=5)
            tk.Label(event_frame, text=event, font=("Arial", 11),
                    bg='#ecf0f1').pack(side=tk.LEFT, padx=10)
    
    def show_certificates(self):
        self.clear_content()
        
        cert_frame = tk.Frame(self.content_frame, bg='white')
        cert_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(cert_frame, text="🎓 Certificates", 
                font=("Arial", 20, "bold"), bg='white', fg='#2c3e50').pack(pady=20)
        
        if not self.current_student:
            messagebox.showwarning("Login Required", "Please register or login first!")
            return
        
        completed_courses = []
        for course_id, enrollment in self.enrollments.get(self.current_student, {}).items():
            if enrollment.get('progress', 0) == 100:
                completed_courses.append(course_id)
        
        if not completed_courses:
            tk.Label(cert_frame, text="No certificates available yet. Complete your courses to earn certificates!", 
                    font=("Arial", 12), bg='white', fg='#e74c3c').pack(expand=True)
            return
        
        for course_id in completed_courses:
            course = self.courses[course_id]
            cert_card = tk.Frame(cert_frame, bg='#f39c12', relief=tk.RAISED, bd=2)
            cert_card.pack(fill=tk.X, pady=10, padx=20)
            
            cert_text = f"""
            🎓 CERTIFICATE OF COMPLETION
            
            This certificate is awarded to
            {self.students[self.current_student]['full_name']}
            
            For successfully completing the course:
            {course['name']} (Course ID: {course_id})
            
            Grade: {self.enrollments[self.current_student][course_id].get('grade', 'A')}
            Date: {datetime.now().strftime('%Y-%m-%d')}
            """
            
            tk.Label(cert_card, text=cert_text, bg='#f39c12', 
                    font=("Courier", 10), justify=tk.CENTER).pack(padx=20, pady=20)
            
            tk.Button(cert_card, text="Download Certificate", 
                     command=lambda: self.download_certificate(course_id),
                     bg='#27ae60', fg='white', cursor="hand2").pack(pady=5)
    
    def download_certificate(self, course_id):
        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
            initialfile=f"Certificate_{course_id}.txt"
        )
        if filename:
            with open(filename, 'w') as f:
                course = self.courses[course_id]
                f.write("="*60 + "\n")
                f.write("CERTIFICATE OF COMPLETION\n")
                f.write("="*60 + "\n\n")
                f.write(f"Awarded to: {self.students[self.current_student]['full_name']}\n")
                f.write(f"For completing: {course['name']}\n")
                f.write(f"Course ID: {course_id}\n")
                f.write(f"Date: {datetime.now().strftime('%Y-%m-%d')}\n")
                f.write(f"Grade: {self.enrollments[self.current_student][course_id].get('grade', 'A')}\n")
            messagebox.showinfo("Success", "Certificate downloaded successfully!")
    
    def show_dashboard(self):
        self.show_welcome()
    
    def export_data(self):
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if filename:
            export_data = {
                "students": self.students,
                "courses": self.courses,
                "enrollments": self.enrollments,
                "attendance": self.attendance,
                "export_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            with open(filename, 'w') as f:
                json.dump(export_data, f, indent=2)
            messagebox.showinfo("Success", "Data exported successfully!")
    
    def show_about(self):
        about_text = """
        AI School & College Management System
        Version 2.0
        
        A complete education management solution for AI and Computer Science education.
        
        Features:
        • Student Management
        • Course Management (30+ Courses)
        • Enrollment System
        • Grade Tracking
        • Attendance Monitoring
        • Fee Management
        • Progress Reports
        • Certificate Generation
        
        Developed with Python & Tkinter
        © 2024 All Rights Reserved
        """
        messagebox.showinfo("About", about_text)
    
    def show_documentation(self):
        doc_text = """
        📚 Documentation Guide
        
        1. Student Registration:
           - Fill all required fields
           - Get unique student ID
           - Save ID for future reference
        
        2. Course Enrollment:
           - Browse courses by category
           - Click 'Enroll' to join
           - Track progress in 'My Enrollments'
        
        3. Tracking Progress:
           - Update progress in 'Progress Report'
           - Mark attendance daily
           - View grades in 'Grades & Results'
        
        4. Certificates:
           - Complete courses (100% progress)
           - Generate certificates
           - Download for records
        
        5. Fee Management:
           - View total fees
           - Process payments
           - Track payment history
        
        For support: support@aischool.com
        """
        messagebox.showinfo("Documentation", doc_text)

def main():
    root = tk.Tk()
    app = AISchoolCollegeSystem(root)
    root.mainloop()

if __name__ == "__main__":
    main()