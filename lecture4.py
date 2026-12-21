import tkinter as tk
from tkinter import messagebox, ttk, scrolledtext
from datetime import datetime, time
import time as time_module
import threading
import json
import os

# ---------------- SHOP TIMING MANAGER ----------------
class ShopTimingManager:
    def __init__(self):
        self.opening_time = time(9, 0)  # 9:00 AM
        self.closing_time = time(22, 0)  # 10:00 PM
        self.lunch_start = time(13, 0)  # 1:00 PM
        self.lunch_end = time(14, 0)    # 2:00 PM
        self.is_holiday = False
        
        # Load saved settings
        self.load_settings()
    
    def load_settings(self):
        """Load shop timing settings from file"""
        try:
            if os.path.exists("shop_settings.json"):
                with open("shop_settings.json", "r") as f:
                    data = json.load(f)
                    self.opening_time = datetime.strptime(data['opening'], "%H:%M").time()
                    self.closing_time = datetime.strptime(data['closing'], "%H:%M").time()
                    self.lunch_start = datetime.strptime(data['lunch_start'], "%H:%M").time()
                    self.lunch_end = datetime.strptime(data['lunch_end'], "%H:%M").time()
        except Exception as e:
            print(f"Error loading settings: {e}")
    
    def save_settings(self):
        """Save shop timing settings to file"""
        try:
            data = {
                'opening': self.opening_time.strftime("%H:%M"),
                'closing': self.closing_time.strftime("%H:%M"),
                'lunch_start': self.lunch_start.strftime("%H:%M"),
                'lunch_end': self.lunch_end.strftime("%H:%M")
            }
            with open("shop_settings.json", "w") as f:
                json.dump(data, f)
            return True
        except Exception as e:
            print(f"Error saving settings: {e}")
            return False
    
    def is_shop_open(self):
        """Check if shop is currently open"""
        try:
            if self.is_holiday:
                return False, "Holiday - Shop Closed 🏖️"
            
            now = datetime.now().time()
            
            # Check if within opening hours
            if now < self.opening_time:
                time_diff = self.get_time_diff(now, self.opening_time)
                return False, f"Will open at {self.opening_time.strftime('%I:%M %p')} (in {time_diff}) ⏰"
            
            if now > self.closing_time:
                return False, f"Closed for today. Opens tomorrow at {self.opening_time.strftime('%I:%M %p')} 🌙"
            
            # Check lunch break
            if self.lunch_start <= now <= self.lunch_end:
                time_diff = self.get_time_diff(now, self.lunch_end)
                return False, f"Lunch Break 🍽️ - Will reopen at {self.lunch_end.strftime('%I:%M %p')} (in {time_diff})"
            
            return True, "Shop is Open! 🟢 Welcome!"
        
        except Exception as e:
            return False, f"Error checking status: {e}"
    
    def get_time_diff(self, current, target):
        """Get time difference string"""
        try:
            current_dt = datetime.combine(datetime.today(), current)
            target_dt = datetime.combine(datetime.today(), target)
            diff = target_dt - current_dt
            seconds = diff.seconds
            hours = seconds // 3600
            minutes = (seconds % 3600) // 60
            if hours > 0:
                return f"{hours} hour(s) {minutes} minute(s)"
            return f"{minutes} minute(s)"
        except:
            return "few minutes"
    
    def get_status_details(self):
        """Get detailed shop status"""
        is_open, message = self.is_shop_open()
        
        details = f"""
{'='*50}
🏪 MEDICAL STORE TIMINGS
{'='*50}

📅 Today: {datetime.now().strftime('%A, %B %d, %Y')}
🕐 Current Time: {datetime.now().strftime('%I:%M:%S %p')}

⏰ Opening Hours:
   • Open: {self.opening_time.strftime('%I:%M %p')}
   • Close: {self.closing_time.strftime('%I:%M %p')}

🍽️ Break Timings:
   • Lunch Break: {self.lunch_start.strftime('%I:%M %p')} - {self.lunch_end.strftime('%I:%M %p')}

{'='*50}
📊 Current Status: {message}
{'='*50}

💊 Emergency Services: 24/7 Available
📞 Helpline: +92-300-1234567
🏥 Emergency: 1122
        """
        return details

# ---------------- MEDICINE STORE SYSTEM ----------------
class MedicineStore:
    def __init__(self):
        self.medicines = {
            "Panadol Tablet": {"price": 20, "stock": 100, "prescription": False, "category": "Painkiller"},
            "Panadol Syrup": {"price": 120, "stock": 50, "prescription": False, "category": "Syrup"},
            "Paracetamol": {"price": 15, "stock": 150, "prescription": False, "category": "Painkiller"},
            "Amoxicillin": {"price": 80, "stock": 75, "prescription": True, "category": "Antibiotic"},
            "Cough Syrup": {"price": 150, "stock": 40, "prescription": False, "category": "Syrup"},
            "Vitamin C": {"price": 60, "stock": 200, "prescription": False, "category": "Supplement"},
            "Ibuprofen": {"price": 50, "stock": 90, "prescription": False, "category": "Painkiller"},
            "ORS Pack": {"price": 30, "stock": 120, "prescription": False, "category": "Hydration"},
            "Insulin Injection": {"price": 500, "stock": 30, "prescription": True, "category": "Diabetes"},
            "Blood Pressure Monitor": {"price": 2500, "stock": 15, "prescription": False, "category": "Equipment"},
            "Face Mask": {"price": 10, "stock": 500, "prescription": False, "category": "Protection"},
            "Hand Sanitizer": {"price": 80, "stock": 100, "prescription": False, "category": "Hygiene"},
            "Thermometer": {"price": 200, "stock": 45, "prescription": False, "category": "Equipment"},
            "First Aid Kit": {"price": 350, "stock": 30, "prescription": False, "category": "Kit"},
            "Vitamin D3": {"price": 90, "stock": 80, "prescription": False, "category": "Supplement"}
        }
        self.cart = {}
        self.order_history = []
        self.total_sales = 0
        self.daily_sales = 0
        
    def get_available_medicines(self):
        """Get medicines with stock > 0"""
        return {k: v for k, v in self.medicines.items() if v['stock'] > 0}
    
    def update_stock(self, item, quantity):
        """Update medicine stock"""
        if item in self.medicines:
            self.medicines[item]['stock'] -= quantity
            amount = self.medicines[item]['price'] * quantity
            self.total_sales += amount
            self.daily_sales += amount
            return True
        return False

# ---------------- MAIN APPLICATION ----------------
class MedicalStoreApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Medical Store Management System - Smart Shop 💊")
        self.root.geometry("1300x800")
        self.root.configure(bg="#2c3e50")
        
        # Initialize systems
        self.shop_timing = ShopTimingManager()
        self.store = MedicineStore()
        
        # Setup UI
        self.setup_ui()
        
        # Start shop status monitor
        self.start_shop_monitor()
        
        # Initial status update
        self.update_shop_status()
        
        # Bind events
        self.root.bind('<F5>', lambda e: self.refresh_display())
        self.root.bind('<Control-t>', lambda e: self.show_timing_settings())
        
        # Auto-refresh time display every second
        self.update_clock()
    
    def update_clock(self):
        """Update clock display"""
        current_time = datetime.now().strftime("%I:%M:%S %p")
        if hasattr(self, 'time_label'):
            self.time_label.config(text=f"🕐 {current_time}")
        self.root.after(1000, self.update_clock)
    
    def setup_ui(self):
        """Setup main user interface"""
        # Main container
        main_container = tk.Frame(self.root, bg="#2c3e50")
        main_container.pack(fill=tk.BOTH, expand=True)
        
        # Top Header with Shop Status
        self.header_frame = tk.Frame(main_container, bg="#1a252f", height=120)
        self.header_frame.pack(fill=tk.X)
        self.header_frame.pack_propagate(False)
        
        # Shop title and status
        title_frame = tk.Frame(self.header_frame, bg="#1a252f")
        title_frame.pack(side=tk.LEFT, padx=20, pady=10)
        
        tk.Label(title_frame, text="🏥 MEDICAL STORE", 
                font=("Arial", 24, "bold"), bg="#1a252f", fg="#e74c3c").pack()
        tk.Label(title_frame, text="Your Health, Our Priority 💊", 
                font=("Arial", 10), bg="#1a252f", fg="#ecf0f1").pack()
        
        # Shop status display
        status_frame = tk.Frame(self.header_frame, bg="#1a252f")
        status_frame.pack(side=tk.RIGHT, padx=20, pady=10)
        
        self.status_indicator = tk.Label(status_frame, text="🟢", 
                                         font=("Arial", 24), bg="#1a252f")
        self.status_indicator.pack()
        
        self.status_label = tk.Label(status_frame, text="Checking Status...", 
                                     font=("Arial", 11, "bold"), 
                                     bg="#1a252f", fg="#ecf0f1", wraplength=300)
        self.status_label.pack()
        
        self.time_label = tk.Label(status_frame, text="", 
                                   font=("Arial", 10), 
                                   bg="#1a252f", fg="#bdc3c7")
        self.time_label.pack()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Shop
        self.shop_frame = tk.Frame(self.notebook, bg="#2c3e50")
        self.notebook.add(self.shop_frame, text="🛒 Shop")
        self.setup_shop_tab()
        
        # Tab 2: Medicine List
        self.medicines_frame = tk.Frame(self.notebook, bg="#2c3e50")
        self.notebook.add(self.medicines_frame, text="💊 Medicines")
        self.setup_medicines_tab()
        
        # Tab 3: Cart
        self.cart_frame = tk.Frame(self.notebook, bg="#2c3e50")
        self.notebook.add(self.cart_frame, text="🛍️ Cart")
        self.setup_cart_tab()
        
        # Tab 4: Shop Info
        self.info_frame = tk.Frame(self.notebook, bg="#2c3e50")
        self.notebook.add(self.info_frame, text="ℹ️ Shop Info")
        self.setup_info_tab()
        
        # Tab 5: Admin
        self.admin_frame = tk.Frame(self.notebook, bg="#2c3e50")
        self.notebook.add(self.admin_frame, text="⚙️ Admin")
        self.setup_admin_tab()
        
        # Status bar
        self.status_bar = tk.Label(main_container, text="✅ System Ready", 
                                   bg="#1a252f", fg="#7f8c8d", 
                                   font=("Arial", 9), anchor="w", padx=10)
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)
    
    def setup_shop_tab(self):
        """Setup shop tab with products"""
        # Search frame
        search_frame = tk.Frame(self.shop_frame, bg="#2c3e50")
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(search_frame, text="🔍 Search Medicine:", 
                bg="#2c3e50", fg="white", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)
        
        self.search_entry = tk.Entry(search_frame, font=("Arial", 12), width=30, bg="#34495e", fg="white")
        self.search_entry.pack(side=tk.LEFT, padx=5)
        self.search_entry.bind('<KeyRelease>', lambda e: self.load_products())
        
        tk.Button(search_frame, text="Clear", command=self.clear_search,
                 bg="#e74c3c", fg="white", cursor="hand2", padx=15).pack(side=tk.LEFT, padx=5)
        
        # Category filter
        tk.Label(search_frame, text="Category:", 
                bg="#2c3e50", fg="white", font=("Arial", 11)).pack(side=tk.LEFT, padx=(20,5))
        
        self.category_var = tk.StringVar(value="All")
        categories = ["All"] + sorted(list(set(m['category'] for m in self.store.medicines.values())))
        self.category_combo = ttk.Combobox(search_frame, textvariable=self.category_var, 
                                          values=categories, width=15, state="readonly")
        self.category_combo.pack(side=tk.LEFT, padx=5)
        self.category_combo.bind('<<ComboboxSelected>>', lambda e: self.load_products())
        
        # Products display area with scrollbar
        canvas_frame = tk.Frame(self.shop_frame, bg="#2c3e50")
        canvas_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.products_canvas = tk.Canvas(canvas_frame, bg="#2c3e50", highlightthickness=0)
        scrollbar = tk.Scrollbar(canvas_frame, orient="vertical", command=self.products_canvas.yview)
        self.products_frame = tk.Frame(self.products_canvas, bg="#2c3e50")
        
        self.products_canvas.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.products_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.canvas_window = self.products_canvas.create_window((0, 0), window=self.products_frame, anchor="nw")
        
        self.products_frame.bind("<Configure>", self.on_frame_configure)
        self.products_canvas.bind("<Configure>", self.on_canvas_configure)
        
        # Mouse wheel scrolling
        def on_mousewheel(event):
            self.products_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
        
        self.products_canvas.bind("<MouseWheel>", on_mousewheel)
        
        # Load products
        self.load_products()
    
    def setup_medicines_tab(self):
        """Setup medicines list tab"""
        # Create treeview with scrollbar
        tree_frame = tk.Frame(self.medicines_frame, bg="#2c3e50")
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        columns = ("Medicine", "Category", "Price (Rs)", "Stock", "Prescription")
        self.medicines_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=20)
        
        # Set column headings and widths
        column_widths = {"Medicine": 250, "Category": 120, "Price (Rs)": 100, "Stock": 100, "Prescription": 120}
        for col in columns:
            self.medicines_tree.heading(col, text=col)
            self.medicines_tree.column(col, width=column_widths.get(col, 150))
        
        # Add scrollbar
        tree_scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.medicines_tree.yview)
        self.medicines_tree.configure(yscrollcommand=tree_scrollbar.set)
        
        self.medicines_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        tree_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Load medicines
        self.load_medicines_list()
        
        # Refresh button
        btn_frame = tk.Frame(self.medicines_frame, bg="#2c3e50")
        btn_frame.pack(pady=10)
        tk.Button(btn_frame, text="🔄 Refresh List", command=self.load_medicines_list,
                 bg="#3498db", fg="white", font=("Arial", 11), cursor="hand2", padx=20).pack()
    
    def setup_cart_tab(self):
        """Setup cart tab"""
        # Cart display
        self.cart_text = scrolledtext.ScrolledText(self.cart_frame, height=15, 
                                                    font=("Courier", 10), 
                                                    bg="#0f3460", fg="#4ecca3",
                                                    wrap=tk.WORD)
        self.cart_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Cart controls
        cart_controls = tk.Frame(self.cart_frame, bg="#2c3e50")
        cart_controls.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(cart_controls, text="🗑️ Clear Cart", command=self.clear_cart,
                 bg="#e74c3c", fg="white", font=("Arial", 11), width=15, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(cart_controls, text="🔄 Update Cart", command=self.update_cart_display,
                 bg="#3498db", fg="white", font=("Arial", 11), width=15, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(cart_controls, text="✅ Checkout", command=self.checkout,
                 bg="#2ecc71", fg="white", font=("Arial", 11, "bold"), width=15, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        # Total display
        self.total_label = tk.Label(self.cart_frame, text="💰 Total: Rs 0", 
                                    font=("Arial", 16, "bold"), 
                                    bg="#2c3e50", fg="#e74c3c")
        self.total_label.pack(pady=10)
    
    def setup_info_tab(self):
        """Setup shop information tab"""
        info_display = scrolledtext.ScrolledText(self.info_frame, wrap=tk.WORD,
                                                  font=("Courier", 11), 
                                                  bg="#0f3460", fg="#4ecca3")
        info_display.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.update_info_display(info_display)
    
    def update_info_display(self, info_display):
        """Update info display content"""
        info_display.delete(1.0, tk.END)
        info_text = self.shop_timing.get_status_details()
        info_text += f"""

📊 STORE STATISTICS
{'='*50}
📦 Total Products: {len(self.store.medicines)}
📊 Total Stock Items: {sum(m['stock'] for m in self.store.medicines.values())}
💰 Total Sales (Lifetime): Rs {self.store.total_sales:,.2f}
📈 Today's Sales: Rs {self.store.daily_sales:,.2f}
🛒 Items in Cart: {len(self.store.cart)}

🚨 EMERGENCY SERVICES
{'='*50}
• 🚑 Ambulance Service: 1122
• 💊 Poison Control: 1090
• 🏥 Medical Helpline: 1033
• 🔥 Rescue Services: 1122

📍 LOCATION
{'='*50}
🏢 123 Medical Street, Healthcare City
📞 Phone: +92-300-1234567
📧 Email: medicalstore@healthcare.com
🌐 Website: www.medicalstore.com

⭐ SERVICES OFFERED
{'='*50}
• 🚚 Home Delivery (During Shop Hours)
• 📋 Online Prescription Upload
• 🩺 Free Health Checkup (Every Monday)
• 👴 Discount for Senior Citizens (15%)
• ⭐ Loyalty Program Available
• 💳 Multiple Payment Options

⚠️ NOTE: Shop operations follow timing schedule.
🚨 Emergency services available 24/7.
        """
        info_display.insert("1.0", info_text)
        info_display.config(state=tk.DISABLED)
    
    def setup_admin_tab(self):
        """Setup admin tab for timing settings"""
        admin_container = tk.Frame(self.admin_frame, bg="#2c3e50")
        admin_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(admin_container, text="⚙️ Shop Timing Settings", 
                font=("Arial", 20, "bold"), bg="#2c3e50", fg="#e74c3c").pack(pady=10)
        
        # Settings frame
        settings_frame = tk.Frame(admin_container, bg="#34495e", relief=tk.RIDGE, borderwidth=2)
        settings_frame.pack(pady=20, padx=50, fill=tk.BOTH)
        
        # Opening time
        time_frame = tk.Frame(settings_frame, bg="#34495e")
        time_frame.pack(pady=15, padx=20)
        
        tk.Label(time_frame, text="Opening Time:", bg="#34495e", fg="white", 
                font=("Arial", 12, "bold")).grid(row=0, column=0, padx=10, pady=5, sticky="e")
        
        open_hour = tk.StringVar(value=f"{self.shop_timing.opening_time.hour:02d}")
        open_minute = tk.StringVar(value=f"{self.shop_timing.opening_time.minute:02d}")
        
        hour_spin = tk.Spinbox(time_frame, from_=0, to=23, format="%02.0f", 
                               width=3, textvariable=open_hour, font=("Arial", 12))
        hour_spin.grid(row=0, column=1, padx=5)
        
        tk.Label(time_frame, text=":", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=0, column=2)
        
        minute_spin = tk.Spinbox(time_frame, from_=0, to=59, format="%02.0f", 
                                 width=3, textvariable=open_minute, font=("Arial", 12))
        minute_spin.grid(row=0, column=3, padx=5)
        
        # Closing time
        tk.Label(time_frame, text="Closing Time:", bg="#34495e", fg="white", 
                font=("Arial", 12, "bold")).grid(row=1, column=0, padx=10, pady=5, sticky="e")
        
        close_hour = tk.StringVar(value=f"{self.shop_timing.closing_time.hour:02d}")
        close_minute = tk.StringVar(value=f"{self.shop_timing.closing_time.minute:02d}")
        
        hour_spin2 = tk.Spinbox(time_frame, from_=0, to=23, format="%02.0f", 
                                width=3, textvariable=close_hour, font=("Arial", 12))
        hour_spin2.grid(row=1, column=1, padx=5)
        
        tk.Label(time_frame, text=":", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=1, column=2)
        
        minute_spin2 = tk.Spinbox(time_frame, from_=0, to=59, format="%02.0f", 
                                  width=3, textvariable=close_minute, font=("Arial", 12))
        minute_spin2.grid(row=1, column=3, padx=5)
        
        # Lunch break start
        tk.Label(time_frame, text="Lunch Start:", bg="#34495e", fg="white", 
                font=("Arial", 12, "bold")).grid(row=2, column=0, padx=10, pady=5, sticky="e")
        
        lunch_start_hour = tk.StringVar(value=f"{self.shop_timing.lunch_start.hour:02d}")
        lunch_start_minute = tk.StringVar(value=f"{self.shop_timing.lunch_start.minute:02d}")
        
        hour_spin3 = tk.Spinbox(time_frame, from_=0, to=23, format="%02.0f", 
                                width=3, textvariable=lunch_start_hour, font=("Arial", 12))
        hour_spin3.grid(row=2, column=1, padx=5)
        
        tk.Label(time_frame, text=":", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=2, column=2)
        
        minute_spin3 = tk.Spinbox(time_frame, from_=0, to=59, format="%02.0f", 
                                  width=3, textvariable=lunch_start_minute, font=("Arial", 12))
        minute_spin3.grid(row=2, column=3, padx=5)
        
        # Lunch break end
        tk.Label(time_frame, text="Lunch End:", bg="#34495e", fg="white", 
                font=("Arial", 12, "bold")).grid(row=3, column=0, padx=10, pady=5, sticky="e")
        
        lunch_end_hour = tk.StringVar(value=f"{self.shop_timing.lunch_end.hour:02d}")
        lunch_end_minute = tk.StringVar(value=f"{self.shop_timing.lunch_end.minute:02d}")
        
        hour_spin4 = tk.Spinbox(time_frame, from_=0, to=23, format="%02.0f", 
                                width=3, textvariable=lunch_end_hour, font=("Arial", 12))
        hour_spin4.grid(row=3, column=1, padx=5)
        
        tk.Label(time_frame, text=":", bg="#34495e", fg="white", font=("Arial", 12)).grid(row=3, column=2)
        
        minute_spin4 = tk.Spinbox(time_frame, from_=0, to=59, format="%02.0f", 
                                  width=3, textvariable=lunch_end_minute, font=("Arial", 12))
        minute_spin4.grid(row=3, column=3, padx=5)
        
        # Save function
        def save_timing():
            try:
                open_time = time(int(open_hour.get()), int(open_minute.get()))
                close_time = time(int(close_hour.get()), int(close_minute.get()))
                lunch_start = time(int(lunch_start_hour.get()), int(lunch_start_minute.get()))
                lunch_end = time(int(lunch_end_hour.get()), int(lunch_end_minute.get()))
                
                self.shop_timing.opening_time = open_time
                self.shop_timing.closing_time = close_time
                self.shop_timing.lunch_start = lunch_start
                self.shop_timing.lunch_end = lunch_end
                
                if self.shop_timing.save_settings():
                    messagebox.showinfo("Success", "✅ Shop timing settings saved successfully!")
                    self.update_shop_status()
                    # Update info tab
                    for child in self.info_frame.winfo_children():
                        if isinstance(child, scrolledtext.ScrolledText):
                            self.update_info_display(child)
                else:
                    messagebox.showerror("Error", "Failed to save settings!")
            except Exception as e:
                messagebox.showerror("Error", f"Invalid time value: {e}")
        
        # Buttons
        btn_frame = tk.Frame(admin_container, bg="#2c3e50")
        btn_frame.pack(pady=20)
        
        tk.Button(btn_frame, text="💾 Save Settings", command=save_timing,
                 bg="#2ecc71", fg="white", font=("Arial", 12, "bold"), 
                 padx=25, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="🔄 Reset to Default", command=self.reset_timing_settings,
                 bg="#e74c3c", fg="white", font=("Arial", 12), 
                 padx=20, pady=8, cursor="hand2").pack(side=tk.LEFT, padx=10)
        
        tk.Label(admin_container, text="ℹ️ Note: Changes will apply immediately", 
                font=("Arial", 9), bg="#2c3e50", fg="#f39c12").pack(pady=10)
    
    def load_products(self):
        """Load products into shop tab"""
        # Clear existing widgets
        for widget in self.products_frame.winfo_children():
            widget.destroy()
        
        # Get filtered products
        search_term = self.search_entry.get().lower().strip()
        category = self.category_var.get()
        
        products = self.store.get_available_medicines()
        
        # Filter products
        filtered_products = {}
        for name, details in products.items():
            if search_term and search_term not in name.lower():
                continue
            if category != "All" and details['category'] != category:
                continue
            filtered_products[name] = details
        
        if not filtered_products:
            tk.Label(self.products_frame, text="🔍 No products found!", 
                    font=("Arial", 14), bg="#2c3e50", fg="#e74c3c").pack(pady=50)
            return
        
        # Create product cards
        row = 0
        col = 0
        for name, details in filtered_products.items():
            card = tk.Frame(self.products_frame, bg="#34495e", relief=tk.RAISED, borderwidth=2)
            card.grid(row=row, column=col, padx=10, pady=10, sticky="nsew")
            
            # Product name
            tk.Label(card, text=name, font=("Arial", 11, "bold"), 
                    bg="#34495e", fg="#e74c3c", wraplength=180).pack(pady=5, padx=10)
            
            # Price
            tk.Label(card, text=f"💰 Price: Rs {details['price']}", 
                    font=("Arial", 10), bg="#34495e", fg="#4ecca3").pack()
            
            # Stock with color coding
            stock = details['stock']
            if stock > 20:
                stock_color = "#2ecc71"
                stock_text = f"✅ In Stock: {stock}"
            elif stock > 5:
                stock_color = "#f39c12"
                stock_text = f"⚠️ Low Stock: {stock}"
            else:
                stock_color = "#e74c3c"
                stock_text = f"🔴 Very Low: {stock}"
            
            tk.Label(card, text=stock_text, font=("Arial", 9), 
                    bg="#34495e", fg=stock_color).pack()
            
            # Category
            tk.Label(card, text=f"📁 {details['category']}", 
                    font=("Arial", 9), bg="#34495e", fg="#3498db").pack()
            
            # Prescription required
            if details['prescription']:
                tk.Label(card, text="📋 Prescription Required", 
                        font=("Arial", 8, "bold"), bg="#34495e", fg="#e74c3c").pack()
            
            # Quantity selector
            qty_frame = tk.Frame(card, bg="#34495e")
            qty_frame.pack(pady=10)
            
            qty_var = tk.IntVar(value=1)
            qty_spin = tk.Spinbox(qty_frame, from_=1, to=min(10, details['stock']), 
                                  textvariable=qty_var, width=5, font=("Arial", 10),
                                  bg="#2c3e50", fg="white")
            qty_spin.pack(side=tk.LEFT, padx=5)
            
            # Add to cart button
            add_btn = tk.Button(qty_frame, text="Add to Cart", 
                               command=lambda n=name, q=qty_var: self.add_to_cart(n, q.get()),
                               bg="#2ecc71", fg="white", font=("Arial", 9, "bold"),
                               cursor="hand2")
            add_btn.pack(side=tk.LEFT, padx=5)
            
            col += 1
            if col >= 3:
                col = 0
                row += 1
        
        # Configure grid weights
        for i in range(3):
            self.products_frame.grid_columnconfigure(i, weight=1)
    
    def load_medicines_list(self):
        """Load medicines into treeview"""
        # Clear existing items
        for item in self.medicines_tree.get_children():
            self.medicines_tree.delete(item)
        
        # Add medicines
        for name, details in self.store.medicines.items():
            prescription = "✅ Required" if details['prescription'] else "❌ No"
            stock = details['stock']
            if stock > 20:
                stock_display = f"🟢 {stock}"
            elif stock > 5:
                stock_display = f"🟡 {stock}"
            else:
                stock_display = f"🔴 {stock}"
            
            self.medicines_tree.insert("", tk.END, values=(
                name, details['category'], f"Rs {details['price']}", 
                stock_display, prescription
            ))
    
    def add_to_cart(self, item, quantity):
        """Add item to cart with shop status check"""
        is_open, message = self.shop_timing.is_shop_open()
        
        if not is_open:
            messagebox.showerror("Shop Closed", 
                                f"Cannot add items!\n\n{message}\n\n"
                                f"📅 Shop Hours:\n"
                                f"• Opening: {self.shop_timing.opening_time.strftime('%I:%M %p')}\n"
                                f"• Closing: {self.shop_timing.closing_time.strftime('%I:%M %p')}\n"
                                f"• Lunch Break: {self.shop_timing.lunch_start.strftime('%I:%M %p')} - {self.shop_timing.lunch_end.strftime('%I:%M %p')}")
            return
        
        if quantity <= 0:
            messagebox.showerror("Error", "Invalid quantity!")
            return
        
        if quantity > self.store.medicines[item]['stock']:
            messagebox.showerror("Out of Stock", f"Only {self.store.medicines[item]['stock']} units available!")
            return
        
        if item in self.store.cart:
            if self.store.cart[item] + quantity > self.store.medicines[item]['stock']:
                messagebox.showerror("Stock Limit", f"Cannot add more than {self.store.medicines[item]['stock']} units!")
                return
            self.store.cart[item] += quantity
        else:
            self.store.cart[item] = quantity
        
        messagebox.showinfo("Added", f"✅ Added {quantity}x {item} to cart!\n\n🛒 Cart Total: {len(self.store.cart)} item(s)")
        self.update_cart_display()
        self.update_status_bar(f"Added {quantity}x {item} to cart")
    
    def update_cart_display(self):
        """Update cart display"""
        self.cart_text.delete(1.0, tk.END)
        
        if not self.store.cart:
            self.cart_text.insert(tk.END, "🛒 Your cart is empty!\n\n", "center")
            self.cart_text.insert(tk.END, "Add items from the Shop tab to continue shopping. 🛍️")
            self.total_label.config(text="💰 Total: Rs 0")
            return
        
        total = 0
        self.cart_text.insert(tk.END, "🛍️ YOUR SHOPPING CART\n", "header")
        self.cart_text.insert(tk.END, "="*50 + "\n\n")
        
        for idx, (item, qty) in enumerate(self.store.cart.items(), 1):
            price = self.store.medicines[item]['price']
            subtotal = price * qty
            total += subtotal
            self.cart_text.insert(tk.END, f"{idx}. {item}\n")
            self.cart_text.insert(tk.END, f"   Quantity: {qty} x Rs {price} = Rs {subtotal}\n\n")
        
        self.cart_text.insert(tk.END, "="*50 + "\n")
        self.cart_text.insert(tk.END, f"💰 SUBTOTAL: Rs {total}\n")
        
        # Apply discount if total > 1000
        if total > 1000:
            discount = total * 0.1
            final_total = total - discount
            self.cart_text.insert(tk.END, f"🎉 DISCOUNT (10%): -Rs {discount:.0f}\n")
            self.cart_text.insert(tk.END, f"💳 FINAL TOTAL: Rs {final_total:.0f}\n")
            self.total_label.config(text=f"💰 Total: Rs {total} → After Discount: Rs {final_total:.0f}")
        else:
            self.cart_text.insert(tk.END, f"💳 TOTAL AMOUNT: Rs {total}\n")
            self.total_label.config(text=f"💰 Total: Rs {total}")
        
        self.cart_text.insert(tk.END, "="*50 + "\n")
    
    def clear_cart(self):
        """Clear cart"""
        if not self.store.cart:
            messagebox.showinfo("Info", "Cart is already empty!")
            return
        
        if messagebox.askyesno("Clear Cart", "⚠️ Are you sure you want to remove all items from cart?"):
            self.store.cart.clear()
            self.update_cart_display()
            self.update_status_bar("Cart cleared")
            messagebox.showinfo("Success", "Cart cleared successfully!")
    
    def checkout(self):
        """Checkout process with timing validation"""
        is_open, message = self.shop_timing.is_shop_open()
        
        if not is_open:
            messagebox.showerror("Shop Closed", 
                                f"Cannot checkout!\n\n{message}\n\n"
                                f"Please visit during shop hours:\n"
                                f"• Opening: {self.shop_timing.opening_time.strftime('%I:%M %p')}\n"
                                f"• Closing: {self.shop_timing.closing_time.strftime('%I:%M %p')}\n"
                                f"• Lunch Break: {self.shop_timing.lunch_start.strftime('%I:%M %p')} - {self.shop_timing.lunch_end.strftime('%I:%M %p')}")
            return
        
        if not self.store.cart:
            messagebox.showwarning("Empty Cart", "No items in cart! Please add items first.")
            return
        
        # Calculate total
        total = sum(self.store.medicines[item]['price'] * qty for item, qty in self.store.cart.items())
        discount = total * 0.1 if total > 1000 else 0
        final_total = total - discount
        
        # Create detailed order summary
        order_items = "\n".join([f"  • {item}: {qty} x Rs {self.store.medicines[item]['price']} = Rs {self.store.medicines[item]['price'] * qty}" 
                                 for item, qty in self.store.cart.items()])
        
        # Confirm order
        if messagebox.askyesno("Confirm Order", 
                              f"📋 ORDER SUMMARY\n\n"
                              f"Items:\n{order_items}\n\n"
                              f"{'='*40}\n"
                              f"Subtotal: Rs {total}\n"
                              f"Discount: Rs {discount:.0f}\n"
                              f"{'='*40}\n"
                              f"Final Total: Rs {final_total:.0f}\n\n"
                              f"🕐 Order Time: {datetime.now().strftime('%I:%M %p')}\n"
                              f"📅 Date: {datetime.now().strftime('%Y-%m-%d')}\n\n"
                              f"Proceed with order?"):
            
            # Update stock
            for item, qty in self.store.cart.items():
                self.store.update_stock(item, qty)
            
            # Save order
            order = {
                "order_id": len(self.store.order_history) + 1,
                "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "items": self.store.cart.copy(),
                "total": total,
                "discount": discount,
                "final_total": final_total
            }
            self.store.order_history.append(order)
            
            # Show success message
            messagebox.showinfo("Order Successful", 
                               f"✅ ORDER PLACED SUCCESSFULLY!\n\n"
                               f"Order #{order['order_id']}\n"
                               f"Time: {datetime.now().strftime('%I:%M %p')}\n"
                               f"Total: Rs {final_total:.0f}\n\n"
                               f"Thank you for shopping at Medical Store! 🏥\n"
                               f"Your order will be delivered soon! 🚚")
            
            # Clear cart
            self.store.cart.clear()
            self.update_cart_display()
            self.load_products()
            self.load_medicines_list()
            self.update_status_bar(f"Order #{order['order_id']} placed successfully!")
    
    def clear_search(self):
        """Clear search"""
        self.search_entry.delete(0, tk.END)
        self.category_var.set("All")
        self.load_products()
    
    def start_shop_monitor(self):
        """Start shop status monitoring thread"""
        def monitor():
            while True:
                try:
                    self.update_shop_status()
                    time_module.sleep(30)  # Check every 30 seconds
                except:
                    break
        
        thread = threading.Thread(target=monitor, daemon=True)
        thread.start()
    
    def update_shop_status(self):
        """Update shop status display"""
        try:
            is_open, message = self.shop_timing.is_shop_open()
            
            # Update UI in main thread
            self.root.after(0, lambda: self._update_status_ui(is_open, message))
        except:
            pass
    
    def _update_status_ui(self, is_open, message):
        """Update status UI elements"""
        try:
            if is_open:
                self.status_indicator.config(text="🟢", fg="#2ecc71")
                self.status_label.config(text=message, fg="#2ecc71")
                # Enable shop tab
                self.notebook.tab(0, state="normal")
            else:
                self.status_indicator.config(text="🔴", fg="#e74c3c")
                self.status_label.config(text=message, fg="#e74c3c")
                # Disable shop tab
                self.notebook.tab(0, state="disabled")
            
            self.update_status_bar(message)
        except:
            pass
    
    def update_status_bar(self, message):
        """Update status bar message"""
        try:
            current_time = datetime.now().strftime("%H:%M:%S")
            self.status_bar.config(text=f"📅 {datetime.now().strftime('%Y-%m-%d')} | 🕐 {current_time} | {message}")
        except:
            pass
    
    def refresh_display(self):
        """Refresh all displays"""
        self.load_products()
        self.load_medicines_list()
        self.update_cart_display()
        self.update_status_bar("Display refreshed")
        
        # Update info tab
        for child in self.info_frame.winfo_children():
            if isinstance(child, scrolledtext.ScrolledText):
                self.update_info_display(child)
    
    def reset_timing_settings(self):
        """Reset timing to default"""
        if messagebox.askyesno("Reset Settings", "Reset all timing settings to default values?"):
            self.shop_timing.opening_time = time(9, 0)
            self.shop_timing.closing_time = time(22, 0)
            self.shop_timing.lunch_start = time(13, 0)
            self.shop_timing.lunch_end = time(14, 0)
            
            self.shop_timing.save_settings()
            messagebox.showinfo("Success", "✅ Reset to default timings!\n\nOpening: 9:00 AM\nClosing: 10:00 PM\nLunch: 1:00 PM - 2:00 PM")
            self.update_shop_status()
            
            # Refresh admin tab
            self.setup_admin_tab()
            
            # Update info tab
            for child in self.info_frame.winfo_children():
                if isinstance(child, scrolledtext.ScrolledText):
                    self.update_info_display(child)
    
    def on_frame_configure(self, event):
        """Reset scroll region"""
        self.products_canvas.configure(scrollregion=self.products_canvas.bbox("all"))
    
    def on_canvas_configure(self, event):
        """Adjust frame width"""
        self.products_canvas.itemconfig(self.canvas_window, width=event.width)
    
    def show_timing_settings(self):
        """Show timing settings dialog"""
        self.notebook.select(4)  # Select admin tab

# ---------------- MAIN EXECUTION ----------------
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = MedicalStoreApp(root)
        
        # Center window
        root.update_idletasks()
        width = 1300
        height = 800
        x = (root.winfo_screenwidth() // 2) - (width // 2)
        y = (root.winfo_screenheight() // 2) - (height // 2)
        root.geometry(f'{width}x{height}+{x}+{y}')
        
        # Set minimum window size
        root.minsize(1000, 600)
        
        # Start main loop
        root.mainloop()
        
    except Exception as e:
        print(f"Error starting application: {e}")
        messagebox.showerror("Startup Error", f"Failed to start application:\n{str(e)}")
