import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from datetime import datetime
import os
import json
import csv

class FileHandlingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📁 File Handling Manager - Complete Edition")
        self.root.geometry("1200x750")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.current_file = None
        self.data_list = []
        self.selected_id = None
        
        # Create UI
        self.create_ui()
        
        # Load default file if exists
        self.load_default_file()
    
    def create_ui(self):
        # Title Bar
        title_frame = tk.Frame(self.root, bg='#2c3e50', height=80)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title = tk.Label(title_frame, text="📁 FILE HANDLING MANAGEMENT SYSTEM", 
                        font=("Arial", 22, "bold"), bg="#2c3e50", fg="white")
        title.pack(expand=True)
        
        subtitle = tk.Label(title_frame, text="Create | Open | Save | Edit | Delete | Search | Export | Import", 
                           font=("Arial", 10), bg="#2c3e50", fg="#ecf0f1")
        subtitle.pack()
        
        # Menu Bar
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File Menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📄 File", menu=file_menu)
        file_menu.add_command(label="📂 New File (Ctrl+N)", command=self.new_file, accelerator="Ctrl+N")
        file_menu.add_command(label="📖 Open File (Ctrl+O)", command=self.open_file, accelerator="Ctrl+O")
        file_menu.add_command(label="💾 Save File (Ctrl+S)", command=self.save_file, accelerator="Ctrl+S")
        file_menu.add_command(label="💿 Save As (Ctrl+Shift+S)", command=self.save_as_file, accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="📤 Export to CSV", command=self.export_csv)
        file_menu.add_command(label="📥 Import CSV", command=self.import_csv)
        file_menu.add_separator()
        file_menu.add_command(label="🚪 Exit (Esc)", command=self.root.quit, accelerator="Esc")
        
        # Data Menu
        data_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="📊 Data", menu=data_menu)
        data_menu.add_command(label="➕ Add Sample Data", command=self.add_sample_data)
        data_menu.add_command(label="🗑️ Delete All Data", command=self.delete_all_data)
        data_menu.add_command(label="📊 Show Statistics", command=self.show_statistics)
        data_menu.add_separator()
        data_menu.add_command(label="🖨️ Print Report", command=self.print_report)
        
        # View Menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="👁️ View", menu=view_menu)
        view_menu.add_command(label="🔄 Refresh Table", command=self.load_data_to_table)
        view_menu.add_command(label="🧹 Clear Search", command=self.clear_search)
        view_menu.add_separator()
        view_menu.add_command(label="📈 Show Summary", command=self.show_statistics)
        
        # Help Menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="❓ Help", menu=help_menu)
        help_menu.add_command(label="📖 User Guide", command=self.show_guide)
        help_menu.add_command(label="ℹ️ About", command=self.show_about)
        
        # Keyboard Shortcuts
        self.root.bind('<Control-n>', lambda e: self.new_file())
        self.root.bind('<Control-o>', lambda e: self.open_file())
        self.root.bind('<Control-s>', lambda e: self.save_file())
        self.root.bind('<Control-S>', lambda e: self.save_as_file())
        self.root.bind('<Escape>', lambda e: self.root.quit())
        
        # Main Container
        main_container = tk.Frame(self.root, bg='#ecf0f1')
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # LEFT PANEL - Input Form
        left_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10), ipadx=20, ipady=20)
        
        # Form Title with Icon
        form_title_frame = tk.Frame(left_panel, bg='white')
        form_title_frame.pack(fill=tk.X, pady=(0,10))
        
        form_title = tk.Label(form_title_frame, text="📝 ENTRY FORM", 
                             font=("Arial", 16, "bold"), bg='white', fg='#2c3e50')
        form_title.pack()
        
        tk.Frame(left_panel, height=2, bg='#2c3e50').pack(fill=tk.X, pady=5)
        
        # ID Field (Auto-generated)
        id_frame = tk.Frame(left_panel, bg='white')
        id_frame.pack(fill=tk.X, pady=(10,5))
        tk.Label(id_frame, text="🆔 ID:", font=("Arial", 11, "bold"), 
                bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.id_entry = tk.Entry(id_frame, width=25, font=("Arial", 11), 
                                 relief=tk.SUNKEN, bd=1, state='readonly', bg='#ecf0f1')
        self.id_entry.pack(side=tk.LEFT, padx=5)
        
        # Name Field
        name_frame = tk.Frame(left_panel, bg='white')
        name_frame.pack(fill=tk.X, pady=5)
        tk.Label(name_frame, text="👤 Name:", font=("Arial", 11, "bold"), 
                bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.name_entry = tk.Entry(name_frame, width=25, font=("Arial", 11), 
                                   relief=tk.SUNKEN, bd=1)
        self.name_entry.pack(side=tk.LEFT, padx=5)
        
        # Email Field
        email_frame = tk.Frame(left_panel, bg='white')
        email_frame.pack(fill=tk.X, pady=5)
        tk.Label(email_frame, text="📧 Email:", font=("Arial", 11, "bold"), 
                bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.email_entry = tk.Entry(email_frame, width=25, font=("Arial", 11), 
                                    relief=tk.SUNKEN, bd=1)
        self.email_entry.pack(side=tk.LEFT, padx=5)
        
        # Phone Field
        phone_frame = tk.Frame(left_panel, bg='white')
        phone_frame.pack(fill=tk.X, pady=5)
        tk.Label(phone_frame, text="📞 Phone:", font=("Arial", 11, "bold"), 
                bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.phone_entry = tk.Entry(phone_frame, width=25, font=("Arial", 11), 
                                    relief=tk.SUNKEN, bd=1)
        self.phone_entry.pack(side=tk.LEFT, padx=5)
        
        # Department Field
        dept_frame = tk.Frame(left_panel, bg='white')
        dept_frame.pack(fill=tk.X, pady=5)
        tk.Label(dept_frame, text="🏢 Department:", font=("Arial", 11, "bold"), 
                bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.dept_combo = ttk.Combobox(dept_frame, width=23, font=("Arial", 11),
                                        values=["IT", "HR", "Sales", "Marketing", "Finance", "Operations", "R&D"])
        self.dept_combo.pack(side=tk.LEFT, padx=5)
        
        # Salary Field
        salary_frame = tk.Frame(left_panel, bg='white')
        salary_frame.pack(fill=tk.X, pady=5)
        tk.Label(salary_frame, text="💰 Salary:", font=("Arial", 11, "bold"), 
                bg='white', width=12, anchor='w').pack(side=tk.LEFT)
        self.salary_entry = tk.Entry(salary_frame, width=25, font=("Arial", 11), 
                                     relief=tk.SUNKEN, bd=1)
        self.salary_entry.pack(side=tk.LEFT, padx=5)
        
        # Buttons
        btn_frame = tk.Frame(left_panel, bg='white')
        btn_frame.pack(fill=tk.X, pady=20)
        
        self.add_btn = tk.Button(btn_frame, text="➕ ADD RECORD", command=self.add_record,
                                bg="#27ae60", fg="white", font=("Arial", 11, "bold"),
                                width=28, pady=10, cursor="hand2", relief=tk.RAISED)
        self.add_btn.pack(pady=5)
        
        self.update_btn = tk.Button(btn_frame, text="✏️ UPDATE RECORD", command=self.update_record,
                                   bg="#3498db", fg="white", font=("Arial", 11, "bold"),
                                   width=28, pady=10, cursor="hand2", state='disabled', relief=tk.RAISED)
        self.update_btn.pack(pady=5)
        
        self.delete_btn = tk.Button(btn_frame, text="🗑️ DELETE RECORD", command=self.delete_record,
                                   bg="#e74c3c", fg="white", font=("Arial", 11, "bold"),
                                   width=28, pady=10, cursor="hand2", state='disabled', relief=tk.RAISED)
        self.delete_btn.pack(pady=5)
        
        self.clear_btn = tk.Button(btn_frame, text="🔄 CLEAR FORM", command=self.clear_form,
                                  bg="#95a5a6", fg="white", font=("Arial", 11, "bold"),
                                  width=28, pady=10, cursor="hand2", relief=tk.RAISED)
        self.clear_btn.pack(pady=5)
        
        # RIGHT PANEL - Data Display
        right_panel = tk.Frame(main_container, bg='white', relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, ipadx=5, ipady=5)
        
        # File Info Bar
        info_frame = tk.Frame(right_panel, bg='#34495e', height=45)
        info_frame.pack(fill=tk.X, padx=10, pady=10)
        info_frame.pack_propagate(False)
        
        self.file_info_label = tk.Label(info_frame, text="📄 No file opened", 
                                        font=("Arial", 10, "bold"), bg='#34495e', fg='white', anchor='w')
        self.file_info_label.pack(side=tk.LEFT, padx=15)
        
        self.record_count_label = tk.Label(info_frame, text="📊 Records: 0", 
                                          font=("Arial", 10, "bold"), bg='#34495e', fg='white', anchor='e')
        self.record_count_label.pack(side=tk.RIGHT, padx=15)
        
        # Search Section
        search_frame = tk.Frame(right_panel, bg='white')
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(search_frame, text="🔍 SEARCH:", font=("Arial", 12, "bold"), 
                bg='white', fg='#2c3e50').pack(side=tk.LEFT, padx=5)
        
        self.search_var = tk.StringVar()
        self.search_var.trace('w', lambda *args: self.search_records())
        
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, 
                                width=45, font=("Arial", 11), relief=tk.SUNKEN, bd=2)
        search_entry.pack(side=tk.LEFT, padx=10)
        
        clear_search_btn = tk.Button(search_frame, text="✖️ Clear", command=self.clear_search,
                                    bg="#e74c3c", fg="white", font=("Arial", 9, "bold"),
                                    cursor="hand2", padx=10)
        clear_search_btn.pack(side=tk.LEFT, padx=5)
        
        refresh_btn = tk.Button(search_frame, text="🔄 Refresh", command=self.load_data_to_table,
                               bg="#2c3e50", fg="white", font=("Arial", 9, "bold"),
                               cursor="hand2", padx=10)
        refresh_btn.pack(side=tk.RIGHT, padx=5)
        
        # Table Frame
        table_frame = tk.Frame(right_panel, bg='white')
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Scrollbars
        scroll_y = tk.Scrollbar(table_frame)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scroll_x = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        # Treeview Table with better styling
        columns = ("ID", "Name", "Email", "Phone", "Department", "Salary", "Date")
        self.tree = ttk.Treeview(table_frame, columns=columns, show="headings",
                                  yscrollcommand=scroll_y.set,
                                  xscrollcommand=scroll_x.set, height=18)
        
        scroll_y.config(command=self.tree.yview)
        scroll_x.config(command=self.tree.xview)
        
        # Column Headings with sorting
        col_widths = {"ID": 60, "Name": 160, "Email": 200, "Phone": 130, 
                      "Department": 120, "Salary": 120, "Date": 150}
        
        for col in columns:
            self.tree.heading(col, text=col, command=lambda c=col: self.sort_column(c))
            self.tree.column(col, width=col_widths.get(col, 100), anchor='center')
        
        # Configure treeview style
        style = ttk.Style()
        style.configure("Treeview", font=("Arial", 10), rowheight=25)
        style.configure("Treeview.Heading", font=("Arial", 11, "bold"))
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind('<<TreeviewSelect>>', self.on_select)
        
        # Status Bar
        self.status_bar = tk.Label(self.root, text="✅ Ready - Create new file or open existing", 
                                   bd=1, relief=tk.SUNKEN, anchor=tk.W,
                                   font=("Arial", 9), bg='#ecf0f1', fg='#2c3e50', padx=10)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def sort_column(self, col):
        """Sort table by column"""
        data_list = [(self.tree.set(child, col), child) for child in self.tree.get_children('')]
        data_list.sort(reverse=False)
        
        for index, (val, child) in enumerate(data_list):
            self.tree.move(child, '', index)
        
        self.status_bar.config(text=f"📊 Sorted by {col}")
    
    def load_default_file(self):
        """Load default data file if exists"""
        if os.path.exists("data.json"):
            self.open_file_by_path("data.json")
        else:
            # Create sample data.json if not exists
            self.create_sample_data_file()
    
    def create_sample_data_file(self):
        """Create sample data file"""
        sample_data = [
            {
                "id": 1,
                "name": "John Doe",
                "email": "john.doe@example.com",
                "phone": "+1 234-567-8900",
                "department": "IT",
                "salary": "75000",
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            },
            {
                "id": 2,
                "name": "Jane Smith",
                "email": "jane.smith@example.com",
                "phone": "+1 234-567-8901",
                "department": "HR",
                "salary": "65000",
                "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
        ]
        
        try:
            with open("data.json", 'w', encoding='utf-8') as f:
                json.dump(sample_data, f, indent=2, ensure_ascii=False)
            self.open_file_by_path("data.json")
        except:
            pass
    
    def new_file(self):
        """Create new file"""
        if self.data_list and messagebox.askyesno("Confirm", "Save current data before creating new file?"):
            self.save_file()
        
        self.data_list = []
        self.current_file = None
        self.load_data_to_table()
        self.file_info_label.config(text="📄 New file (unsaved)")
        self.record_count_label.config(text="📊 Records: 0")
        self.status_bar.config(text="✅ Created new file")
        self.clear_form()
    
    def open_file(self):
        """Open file dialog"""
        filename = filedialog.askopenfilename(
            title="Open File",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            self.open_file_by_path(filename)
    
    def open_file_by_path(self, filename):
        """Open file by path"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.data_list = json.load(f)
            
            self.current_file = filename
            self.load_data_to_table()
            self.file_info_label.config(text=f"📄 {os.path.basename(filename)}")
            self.record_count_label.config(text=f"📊 Records: {len(self.data_list)}")
            self.status_bar.config(text=f"✅ Opened: {os.path.basename(filename)}")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open file:\n{str(e)}")
    
    def save_file(self):
        """Save current file"""
        if not self.current_file:
            self.save_as_file()
        else:
            try:
                with open(self.current_file, 'w', encoding='utf-8') as f:
                    json.dump(self.data_list, f, indent=2, ensure_ascii=False)
                self.status_bar.config(text=f"✅ Saved: {os.path.basename(self.current_file)}")
                self.file_info_label.config(text=f"📄 {os.path.basename(self.current_file)}")
                messagebox.showinfo("Success", "File saved successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save:\n{str(e)}")
    
    def save_as_file(self):
        """Save as new file"""
        filename = filedialog.asksaveasfilename(
            title="Save As",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            self.current_file = filename
            self.save_file()
    
    def export_csv(self):
        """Export data to CSV"""
        if not self.data_list:
            messagebox.showwarning("Warning", "No data to export!")
            return
        
        filename = filedialog.asksaveasfilename(
            title="Export CSV",
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv")]
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='', encoding='utf-8') as f:
                    writer = csv.writer(f)
                    writer.writerow(["ID", "Name", "Email", "Phone", "Department", "Salary", "Date"])
                    
                    for record in self.data_list:
                        writer.writerow([
                            record.get('id', ''),
                            record.get('name', ''),
                            record.get('email', ''),
                            record.get('phone', ''),
                            record.get('department', ''),
                            record.get('salary', ''),
                            record.get('date', '')
                        ])
                
                messagebox.showinfo("Success", f"✅ Exported to:\n{filename}")
                self.status_bar.config(text=f"✅ Exported to CSV: {os.path.basename(filename)}")
            except Exception as e:
                messagebox.showerror("Error", f"Export failed:\n{str(e)}")
    
    def import_csv(self):
        """Import data from CSV"""
        filename = filedialog.askopenfilename(
            title="Import CSV",
            filetypes=[("CSV files", "*.csv")]
        )
        
        if filename:
            try:
                with open(filename, 'r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    new_records = []
                    for row in reader:
                        record = {
                            'id': len(self.data_list) + len(new_records) + 1,
                            'name': row.get('Name', ''),
                            'email': row.get('Email', ''),
                            'phone': row.get('Phone', ''),
                            'department': row.get('Department', ''),
                            'salary': row.get('Salary', ''),
                            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        }
                        new_records.append(record)
                    
                    self.data_list.extend(new_records)
                    self.load_data_to_table()
                    self.record_count_label.config(text=f"📊 Records: {len(self.data_list)}")
                    messagebox.showinfo("Success", f"✅ Imported {len(new_records)} records")
                    self.status_bar.config(text=f"✅ Imported {len(new_records)} records from CSV")
                    
                    if self.current_file:
                        self.save_file()
            except Exception as e:
                messagebox.showerror("Error", f"Import failed:\n{str(e)}")
    
    def add_record(self):
        """Add new record"""
        name = self.name_entry.get().strip()
        email = self.email_entry.get().strip()
        phone = self.phone_entry.get().strip()
        department = self.dept_combo.get()
        salary = self.salary_entry.get().strip()
        
        # Validation
        if not name:
            messagebox.showwarning("Validation Error", "❌ Please enter Name!")
            self.name_entry.focus()
            return
        
        if not email:
            messagebox.showwarning("Validation Error", "❌ Please enter Email!")
            self.email_entry.focus()
            return
        
        if '@' not in email or '.' not in email:
            messagebox.showwarning("Validation Error", "❌ Please enter a valid Email address!")
            self.email_entry.focus()
            return
        
        if salary and not salary.replace('.', '').isdigit():
            messagebox.showwarning("Validation Error", "❌ Salary must be a number!")
            self.salary_entry.focus()
            return
        
        # Create record
        record = {
            'id': len(self.data_list) + 1,
            'name': name,
            'email': email,
            'phone': phone if phone else 'N/A',
            'department': department if department else 'General',
            'salary': salary if salary else '0',
            'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.data_list.append(record)
        self.load_data_to_table()
        self.clear_form()
        self.record_count_label.config(text=f"📊 Records: {len(self.data_list)}")
        self.status_bar.config(text=f"✅ Added: {name}")
        
        if self.current_file:
            self.save_file()
    
    def update_record(self):
        """Update existing record"""
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record first!")
            return
        
        index = self.selected_id - 1
        if 0 <= index < len(self.data_list):
            name = self.name_entry.get().strip()
            email = self.email_entry.get().strip()
            phone = self.phone_entry.get().strip()
            department = self.dept_combo.get()
            salary = self.salary_entry.get().strip()
            
            if not name or not email:
                messagebox.showwarning("Validation Error", "❌ Name and Email are required!")
                return
            
            if '@' not in email or '.' not in email:
                messagebox.showwarning("Validation Error", "❌ Invalid email format!")
                return
            
            self.data_list[index] = {
                'id': self.selected_id,
                'name': name,
                'email': email,
                'phone': phone if phone else 'N/A',
                'department': department if department else 'General',
                'salary': salary if salary else '0',
                'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }
            
            self.load_data_to_table()
            self.clear_form()
            self.status_bar.config(text=f"✅ Updated: {name}")
            
            if self.current_file:
                self.save_file()
    
    def delete_record(self):
        """Delete selected record"""
        if not self.selected_id:
            messagebox.showwarning("Warning", "⚠️ Please select a record first!")
            return
        
        if messagebox.askyesno("Confirm Delete", "🗑️ Are you sure you want to delete this record?\n\nThis action cannot be undone!"):
            index = self.selected_id - 1
            if 0 <= index < len(self.data_list):
                deleted_name = self.data_list[index]['name']
                del self.data_list[index]
                
                # Re-index IDs
                for i, record in enumerate(self.data_list, 1):
                    record['id'] = i
                
                self.load_data_to_table()
                self.clear_form()
                self.record_count_label.config(text=f"📊 Records: {len(self.data_list)}")
                self.status_bar.config(text=f"✅ Deleted: {deleted_name}")
                
                if self.current_file:
                    self.save_file()
    
    def delete_all_data(self):
        """Delete all data"""
        if not self.data_list:
            messagebox.showwarning("Warning", "⚠️ No data to delete!")
            return
        
        if messagebox.askyesno("Confirm Delete All", "⚠️⚠️⚠️ WARNING ⚠️⚠️⚠️\n\nDelete ALL records?\n\nThis action CANNOT be undone!"):
            self.data_list = []
            self.load_data_to_table()
            self.clear_form()
            self.record_count_label.config(text="📊 Records: 0")
            self.status_bar.config(text="✅ Deleted all records")
            
            if self.current_file:
                self.save_file()
    
    def add_sample_data(self):
        """Add sample data for testing"""
        sample_records = [
            {'name': 'John Doe', 'email': 'john.doe@example.com', 'phone': '+1 234-567-8900', 'department': 'IT', 'salary': '75000'},
            {'name': 'Jane Smith', 'email': 'jane.smith@example.com', 'phone': '+1 234-567-8901', 'department': 'HR', 'salary': '65000'},
            {'name': 'Mike Johnson', 'email': 'mike.johnson@example.com', 'phone': '+1 234-567-8902', 'department': 'Sales', 'salary': '70000'},
            {'name': 'Sarah Williams', 'email': 'sarah.williams@example.com', 'phone': '+1 234-567-8903', 'department': 'Marketing', 'salary': '68000'},
            {'name': 'David Brown', 'email': 'david.brown@example.com', 'phone': '+1 234-567-8904', 'department': 'Finance', 'salary': '80000'},
            {'name': 'Emily Davis', 'email': 'emily.davis@example.com', 'phone': '+1 234-567-8905', 'department': 'Operations', 'salary': '62000'},
            {'name': 'Robert Wilson', 'email': 'robert.wilson@example.com', 'phone': '+1 234-567-8906', 'department': 'R&D', 'salary': '85000'},
            {'name': 'Lisa Anderson', 'email': 'lisa.anderson@example.com', 'phone': '+1 234-567-8907', 'department': 'IT', 'salary': '72000'}
        ]
        
        for record in sample_records:
            new_id = len(self.data_list) + 1
            self.data_list.append({
                'id': new_id,
                'name': record['name'],
                'email': record['email'],
                'phone': record['phone'],
                'department': record['department'],
                'salary': record['salary'],
                'date': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            })
        
        self.load_data_to_table()
        self.record_count_label.config(text=f"📊 Records: {len(self.data_list)}")
        self.status_bar.config(text=f"✅ Added {len(sample_records)} sample records")
        
        if self.current_file:
            self.save_file()
    
    def show_statistics(self):
        """Show data statistics"""
        if not self.data_list:
            messagebox.showinfo("Statistics", "📊 No data available!")
            return
        
        total_records = len(self.data_list)
        departments = {}
        total_salary = 0
        max_salary = 0
        min_salary = float('inf')
        
        for record in self.data_list:
            dept = record.get('department', 'General')
            departments[dept] = departments.get(dept, 0) + 1
            
            salary = record.get('salary', '0')
            try:
                salary_val = float(salary) if salary else 0
                total_salary += salary_val
                max_salary = max(max_salary, salary_val)
                min_salary = min(min_salary, salary_val)
            except:
                pass
        
        avg_salary = total_salary / total_records if total_records > 0 else 0
        
        stats_text = f"""
╔══════════════════════════════════════╗
║       📊 DATA STATISTICS             ║
╚══════════════════════════════════════╝

📈 TOTAL RECORDS: {total_records}

💰 SALARY STATISTICS:
   • Average Salary: ${avg_salary:,.2f}
   • Total Salary: ${total_salary:,.2f}
   • Highest Salary: ${max_salary:,.2f}
   • Lowest Salary: ${min_salary:,.2f} (if min_salary != float('inf') else 'N/A')

📊 DEPARTMENT DISTRIBUTION:
"""
        for dept, count in departments.items():
            percentage = (count / total_records) * 100
            stats_text += f"   • {dept}: {count} employees ({percentage:.1f}%)\n"
        
        stats_text += f"""
💡 QUICK TIPS:
   • Click column headers to sort
   • Use search box to filter
   • Export to CSV for Excel
"""
        
        messagebox.showinfo("Statistics", stats_text)
    
    def print_report(self):
        """Print simple report"""
        if not self.data_list:
            messagebox.showwarning("Warning", "No data to print!")
            return
        
        report_text = "=" * 60 + "\n"
        report_text += "EMPLOYEE REPORT\n"
        report_text += f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n"
        report_text += "=" * 60 + "\n\n"
        
        for record in self.data_list:
            report_text += f"ID: {record.get('id')}\n"
            report_text += f"Name: {record.get('name')}\n"
            report_text += f"Email: {record.get('email')}\n"
            report_text += f"Department: {record.get('department')}\n"
            report_text += f"Salary: ${record.get('salary')}\n"
            report_text += "-" * 40 + "\n"
        
        messagebox.showinfo("Report", report_text[:2000])  # Limit length
    
    def show_guide(self):
        """Show user guide"""
        guide_text = """
📖 USER GUIDE - File Handling Manager

🔹 BASIC OPERATIONS:
   1. Create New File (Ctrl+N) - Start fresh
   2. Open File (Ctrl+O) - Load existing JSON
   3. Save File (Ctrl+S) - Save current data
   4. Save As (Ctrl+Shift+S) - Save as new file

🔹 DATA MANAGEMENT:
   • Add - Fill form and click ADD
   • Update - Select record, edit, click UPDATE
   • Delete - Select record, click DELETE
   • Search - Type in search box (real-time)

🔹 FILE FORMATS:
   • JSON - Native format (preserves all data)
   • CSV - Excel compatible (export/import)

🔹 TIPS:
   • Click column headers to sort
   • Use sample data for testing
   • Auto-save enabled when file is open
   • Statistics show salary analysis

🔹 KEYBOARD SHORTCUTS:
   Ctrl+N     - New File
   Ctrl+O     - Open File
   Ctrl+S     - Save File
   Esc        - Exit
"""
        messagebox.showinfo("User Guide", guide_text)
    
    def show_about(self):
        """Show about dialog"""
        about_text = """
╔══════════════════════════════════════╗
║   📁 FILE HANDLING MANAGEMENT SYSTEM  ║
╚══════════════════════════════════════╝

Version: 2.0 Professional
Created with: Python 3.x & Tkinter

✨ FEATURES:
   • Complete CRUD operations
   • JSON & CSV file support
   • Real-time search
   • Data statistics & analysis
   • Export/Import capabilities
   • Keyboard shortcuts
   • Professional UI design

📧 Support: Built with ❤️ for you!

© 2024 - All Rights Reserved
"""
        messagebox.showinfo("About", about_text)
    
    def search_records(self):
        """Search records"""
        search_term = self.search_var.get().lower().strip()
        
        if not search_term:
            self.load_data_to_table()
            return
        
        # Clear table
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        count = 0
        for record in self.data_list:
            name = record.get('name', '').lower()
            email = record.get('email', '').lower()
            dept = record.get('department', '').lower()
            
            if search_term in name or search_term in email or search_term in dept:
                self.tree.insert("", tk.END, values=(
                    record.get('id', ''),
                    record.get('name', ''),
                    record.get('email', ''),
                    record.get('phone', ''),
                    record.get('department', ''),
                    f"${record.get('salary', '0')}",
                    record.get('date', '')
                ))
                count += 1
        
        self.status_bar.config(text=f"🔍 Found {count} matching records")
    
    def clear_search(self):
        """Clear search"""
        self.search_var.set("")
        self.load_data_to_table()
        self.status_bar.config(text="✅ Search cleared")
    
    def load_data_to_table(self):
        """Load data to table"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Add all records
        for record in self.data_list:
            self.tree.insert("", tk.END, values=(
                record.get('id', ''),
                record.get('name', ''),
                record.get('email', ''),
                record.get('phone', ''),
                record.get('department', ''),
                f"${record.get('salary', '0')}",
                record.get('date', '')
            ))
    
    def on_select(self, event):
        """Handle selection"""
        selected = self.tree.selection()
        if selected:
            values = self.tree.item(selected[0])['values']
            
            self.selected_id = int(values[0])
            self.id_entry.config(state='normal')
            self.id_entry.delete(0, tk.END)
            self.id_entry.insert(0, values[0])
            self.id_entry.config(state='readonly')
            
            self.name_entry.delete(0, tk.END)
            self.name_entry.insert(0, values[1])
            
            self.email_entry.delete(0, tk.END)
            self.email_entry.insert(0, values[2])
            
            self.phone_entry.delete(0, tk.END)
            self.phone_entry.insert(0, values[3])
            
            self.dept_combo.set(values[4])
            
            salary = values[5].replace('$', '')
            self.salary_entry.delete(0, tk.END)
            self.salary_entry.insert(0, salary)
            
            self.add_btn.config(state='disabled')
            self.update_btn.config(state='normal')
            self.delete_btn.config(state='normal')
            
            self.status_bar.config(text=f"📝 Selected: {values[1]}")
    
    def clear_form(self):
        """Clear form"""
        self.id_entry.config(state='normal')
        self.id_entry.delete(0, tk.END)
        self.id_entry.config(state='readonly')
        
        self.name_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.dept_combo.set('')
        self.salary_entry.delete(0, tk.END)
        
        self.selected_id = None
        self.search_var.set("")
        
        self.add_btn.config(state='normal')
        self.update_btn.config(state='disabled')
        self.delete_btn.config(state='disabled')
        
        self.status_bar.config(text="✨ Form cleared - Ready for new entry")
        self.name_entry.focus()

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    
    # Set window icon (optional)
    try:
        root.iconbitmap('icon.ico')
    except:
        pass
    
    # Center window
    width = 1200
    height = 750
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    # Make window resizable
    root.minsize(900, 600)
    
    # Create and run app
    app = FileHandlingApp(root)
    root.mainloop()