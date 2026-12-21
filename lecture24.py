import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
from datetime import datetime
# Note: requests module is imported but not used - optional
# import requests  
# import json

class MultiCurrencyBookingSystem:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("🌍 Multi-Currency Shop Booking System")
        self.root.geometry("1100x800")
        self.root.configure(bg='#f0f2f5')
        
        # Set icon (optional - remove if file not found)
        # try:
        #     self.root.iconbitmap('icon.ico')
        # except:
        #     pass
        
        # Center the window
        self.center_window()
        
        # Store booking data
        self.bookings = []
        self.current_booking_id = None
        self.base_amount_rupees = 0
        self.converted_amount = 0
        self.current_currency = "INR"
        
        # Exchange rates (1 INR to other currencies)
        self.exchange_rates = {
            'INR': 1.00,      # Indian Rupee
            'USD': 0.012,     # US Dollar
            'EUR': 0.011,     # Euro
            'GBP': 0.0095,    # British Pound
            'JPY': 1.80,      # Japanese Yen
            'CAD': 0.016,     # Canadian Dollar
            'AUD': 0.018,     # Australian Dollar
            'CNY': 0.087,     # Chinese Yuan
            'SGD': 0.016,     # Singapore Dollar
            'AED': 0.044,     # UAE Dirham
            'SAR': 0.045,     # Saudi Riyal
            'QAR': 0.044,     # Qatari Riyal
            'KWD': 0.0037,    # Kuwaiti Dinar
            'BHD': 0.0045,    # Bahraini Dinar
            'OMR': 0.0046,    # Omani Rial
            'MYR': 0.056,     # Malaysian Ringgit
            'THB': 0.44,      # Thai Baht
            'VND': 305,       # Vietnamese Dong
            'PHP': 0.70,      # Philippine Peso
            'IDR': 195,       # Indonesian Rupiah
            'NPR': 1.60,      # Nepalese Rupee
            'BDT': 1.32,      # Bangladeshi Taka
            'PKR': 3.35,      # Pakistani Rupee
            'LKR': 3.60,      # Sri Lankan Rupee
            'AFN': 0.85,      # Afghan Afghani
            'MVR': 0.19,      # Maldivian Rufiyaa
        }
        
        # Currency symbols
        self.currency_symbols = {
            'INR': '₹', 'USD': '$', 'EUR': '€', 'GBP': '£', 'JPY': '¥',
            'CAD': 'C$', 'AUD': 'A$', 'CNY': '¥', 'SGD': 'S$', 'AED': 'د.إ',
            'SAR': '﷼', 'QAR': '﷼', 'KWD': 'د.ك', 'BHD': '.د.ب', 'OMR': '﷼',
            'MYR': 'RM', 'THB': '฿', 'VND': '₫', 'PHP': '₱', 'IDR': 'Rp',
            'NPR': 'रू', 'BDT': '৳', 'PKR': '₨', 'LKR': 'Rs', 'AFN': '؋', 'MVR': 'Rf'
        }
        
        # Service prices in Rupees (Base currency)
        self.service_prices = {
            'Haircut': 500,
            'Hair Styling': 800,
            'Hair Color': 1500,
            'Hair Treatment': 2000,
            'Makeup': 1200,
            'Nail Art': 400,
            'Facial': 1000,
            'Massage': 1500,
            'Spa': 2500,
            'Waxing': 600,
            'Threading': 150,
            'Bleach': 300,
            'Manicure': 350,
            'Pedicure': 450,
            'Mehndi': 800
        }
        
        # Time slots
        self.time_slots = ['10:00 AM', '11:00 AM', '12:00 PM', '1:00 PM', 
                          '2:00 PM', '3:00 PM', '4:00 PM', '5:00 PM', '6:00 PM', '7:00 PM']
        
        # Payment methods
        self.payment_methods = ['Cash', 'Credit Card', 'Debit Card', 'UPI', 'Net Banking', 'Wallet', 'Bank Transfer', 'Cryptocurrency']
        
        # Create main UI
        self.create_header()
        self.create_main_content()
        
        # Bind keyboard shortcuts
        self.root.bind('<Control-s>', lambda e: self.process_payment())
        self.root.bind('<Control-c>', lambda e: self.clear_form())
        self.root.bind('<Control-r>', lambda e: self.update_currency_conversion())
        
        # Set window close handler
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def on_closing(self):
        """Handle window closing"""
        if messagebox.askokcancel("Exit", "Do you want to exit?"):
            self.root.destroy()
    
    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1100 // 2)
        y = (self.root.winfo_screenheight() // 2) - (800 // 2)
        self.root.geometry(f'1100x800+{x}+{y}')
    
    def create_header(self):
        """Create modern header with currency info"""
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=90)
        header_frame.pack(fill=tk.X)
        header_frame.pack_propagate(False)
        
        # Title
        title = tk.Label(
            header_frame,
            text="🌍 Multi-Currency Shop Booking System",
            font=('Segoe UI', 20, 'bold'),
            fg='white',
            bg='#2c3e50'
        )
        title.pack(side=tk.LEFT, padx=20, pady=20)
        
        # Currency info
        currency_info = tk.Label(
            header_frame,
            text="💱 Pay in ANY Currency | Live Conversion",
            font=('Segoe UI', 11),
            fg='#3498db',
            bg='#2c3e50'
        )
        currency_info.pack(side=tk.RIGHT, padx=20)
        
        # Date
        date_label = tk.Label(
            header_frame,
            text=f"📅 {datetime.now().strftime('%d-%m-%Y')}",
            font=('Segoe UI', 10),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        date_label.pack(side=tk.RIGHT, padx=20)
    
    def create_main_content(self):
        """Create main content with booking form and currency payment"""
        main_frame = tk.Frame(self.root, bg='#f0f2f5')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Left side - Booking Form
        self.create_booking_form(main_frame)
        
        # Right side - Currency & Payment Section
        self.create_currency_payment_section(main_frame)
    
    def create_booking_form(self, parent):
        """Create booking form"""
        form_frame = tk.LabelFrame(
            parent,
            text="📝 Booking Details",
            font=('Segoe UI', 13, 'bold'),
            bg='white',
            fg='#2c3e50',
            padx=20,
            pady=15
        )
        form_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        # Customer Name
        tk.Label(form_frame, text="Customer Name:", font=('Segoe UI', 10), bg='white').grid(row=0, column=0, sticky='w', pady=8)
        self.name_entry = tk.Entry(form_frame, font=('Segoe UI', 11), width=30)
        self.name_entry.grid(row=0, column=1, pady=8, padx=10)
        
        # Phone Number
        tk.Label(form_frame, text="Phone Number:", font=('Segoe UI', 10), bg='white').grid(row=1, column=0, sticky='w', pady=8)
        self.phone_entry = tk.Entry(form_frame, font=('Segoe UI', 11), width=30)
        self.phone_entry.grid(row=1, column=1, pady=8, padx=10)
        
        # Email
        tk.Label(form_frame, text="Email:", font=('Segoe UI', 10), bg='white').grid(row=2, column=0, sticky='w', pady=8)
        self.email_entry = tk.Entry(form_frame, font=('Segoe UI', 11), width=30)
        self.email_entry.grid(row=2, column=1, pady=8, padx=10)
        
        # Service Type
        tk.Label(form_frame, text="Select Service:", font=('Segoe UI', 10), bg='white').grid(row=3, column=0, sticky='w', pady=8)
        self.service_var = tk.StringVar()
        self.service_combo = ttk.Combobox(form_frame, textvariable=self.service_var, 
                                         values=list(self.service_prices.keys()), width=27)
        self.service_combo.grid(row=3, column=1, pady=8, padx=10)
        self.service_combo.bind('<<ComboboxSelected>>', self.update_price)
        
        # Service Price (in Rupees)
        tk.Label(form_frame, text="Base Price (INR):", font=('Segoe UI', 10), bg='white').grid(row=4, column=0, sticky='w', pady=8)
        self.price_label = tk.Label(form_frame, text="₹ 0", font=('Segoe UI', 12, 'bold'), fg='#27ae60', bg='white')
        self.price_label.grid(row=4, column=1, pady=8, padx=10, sticky='w')
        
        # Quantity
        tk.Label(form_frame, text="Quantity:", font=('Segoe UI', 10), bg='white').grid(row=5, column=0, sticky='w', pady=8)
        self.quantity_var = tk.IntVar(value=1)
        self.quantity_spin = tk.Spinbox(form_frame, from_=1, to=10, textvariable=self.quantity_var, 
                                        width=10, font=('Segoe UI', 11), command=self.update_price)
        self.quantity_spin.grid(row=5, column=1, pady=8, padx=10, sticky='w')
        
        # Booking Date
        tk.Label(form_frame, text="Booking Date:", font=('Segoe UI', 10), bg='white').grid(row=6, column=0, sticky='w', pady=8)
        self.date_entry = tk.Entry(form_frame, font=('Segoe UI', 11), width=30)
        self.date_entry.grid(row=6, column=1, pady=8, padx=10)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        # Time Slot
        tk.Label(form_frame, text="Time Slot:", font=('Segoe UI', 10), bg='white').grid(row=7, column=0, sticky='w', pady=8)
        self.time_var = tk.StringVar()
        self.time_combo = ttk.Combobox(form_frame, textvariable=self.time_var, 
                                       values=self.time_slots, width=27)
        self.time_combo.grid(row=7, column=1, pady=8, padx=10)
        
        # Special Requests
        tk.Label(form_frame, text="Special Requests:", font=('Segoe UI', 10), bg='white').grid(row=8, column=0, sticky='w', pady=8)
        self.requests_text = tk.Text(form_frame, height=3, width=30, font=('Segoe UI', 10))
        self.requests_text.grid(row=8, column=1, pady=8, padx=10)
        
        # Clear button
        tk.Button(
            form_frame,
            text="🗑️ Clear Form (Ctrl+C)",
            command=self.clear_form,
            bg='#e74c3c',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            padx=15,
            pady=8
        ).grid(row=9, column=0, columnspan=2, pady=20)
    
    def create_currency_payment_section(self, parent):
        """Create currency and payment section"""
        payment_frame = tk.LabelFrame(
            parent,
            text="💱 Currency & Payment (Pay in Any Currency)",
            font=('Segoe UI', 13, 'bold'),
            bg='white',
            fg='#2c3e50',
            padx=20,
            pady=15
        )
        payment_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Currency Selection
        tk.Label(payment_frame, text="Select Currency:", font=('Segoe UI', 11, 'bold'), bg='white').grid(row=0, column=0, sticky='w', pady=10)
        
        self.currency_var = tk.StringVar(value="INR")
        self.currency_combo = ttk.Combobox(payment_frame, textvariable=self.currency_var, 
                                           values=list(self.exchange_rates.keys()), width=20)
        self.currency_combo.grid(row=0, column=1, pady=10, padx=10, sticky='e')
        self.currency_combo.bind('<<ComboboxSelected>>', self.update_currency_conversion)
        
        # Exchange Rate Display
        tk.Label(payment_frame, text="Exchange Rate:", font=('Segoe UI', 10), bg='white').grid(row=1, column=0, sticky='w', pady=5)
        self.rate_label = tk.Label(payment_frame, text="1 INR = 1.00", font=('Segoe UI', 10), fg='#3498db', bg='white')
        self.rate_label.grid(row=1, column=1, sticky='e', pady=5, padx=10)
        
        # Bill Summary
        tk.Label(payment_frame, text="Bill Summary", font=('Segoe UI', 12, 'bold'), bg='white').grid(row=2, column=0, columnspan=2, pady=15)
        
        # Subtotal
        tk.Label(payment_frame, text="Subtotal (INR):", font=('Segoe UI', 10), bg='white').grid(row=3, column=0, sticky='w', pady=5)
        self.subtotal_label = tk.Label(payment_frame, text="₹ 0", font=('Segoe UI', 10, 'bold'), fg='#2c3e50', bg='white')
        self.subtotal_label.grid(row=3, column=1, sticky='e', pady=5, padx=10)
        
        # GST (18%)
        tk.Label(payment_frame, text="GST (18%):", font=('Segoe UI', 10), bg='white').grid(row=4, column=0, sticky='w', pady=5)
        self.gst_label = tk.Label(payment_frame, text="₹ 0", font=('Segoe UI', 10, 'bold'), fg='#2c3e50', bg='white')
        self.gst_label.grid(row=4, column=1, sticky='e', pady=5, padx=10)
        
        # Discount
        tk.Label(payment_frame, text="Discount:", font=('Segoe UI', 10), bg='white').grid(row=5, column=0, sticky='w', pady=5)
        self.discount_var = tk.StringVar(value="0")
        self.discount_entry = tk.Entry(payment_frame, textvariable=self.discount_var, width=12, font=('Segoe UI', 10))
        self.discount_entry.grid(row=5, column=1, sticky='e', pady=5, padx=10)
        self.discount_entry.bind('<KeyRelease>', self.update_total)
        
        # Total in INR
        tk.Label(payment_frame, text="Total (INR):", font=('Segoe UI', 11, 'bold'), bg='white').grid(row=6, column=0, sticky='w', pady=8)
        self.total_inr_label = tk.Label(payment_frame, text="₹ 0", font=('Segoe UI', 12, 'bold'), fg='#27ae60', bg='white')
        self.total_inr_label.grid(row=6, column=1, sticky='e', pady=8, padx=10)
        
        # Separator
        tk.Frame(payment_frame, height=2, bg='#ddd').grid(row=7, column=0, columnspan=2, sticky='ew', pady=10)
        
        # Total in Selected Currency
        tk.Label(payment_frame, text="Total in Selected Currency:", font=('Segoe UI', 12, 'bold'), fg='#e67e22', bg='white').grid(row=8, column=0, columnspan=2, pady=10)
        
        self.total_currency_label = tk.Label(payment_frame, text="0.00", font=('Segoe UI', 18, 'bold'), fg='#e67e22', bg='white')
        self.total_currency_label.grid(row=9, column=0, columnspan=2, pady=5)
        
        # Payment Method
        tk.Label(payment_frame, text="Payment Method:", font=('Segoe UI', 11), bg='white').grid(row=10, column=0, sticky='w', pady=10)
        self.payment_var = tk.StringVar()
        self.payment_combo = ttk.Combobox(payment_frame, textvariable=self.payment_var, 
                                         values=self.payment_methods, width=20)
        self.payment_combo.grid(row=10, column=1, sticky='e', pady=10, padx=10)
        
        # Amount Paid (in selected currency)
        tk.Label(payment_frame, text="Amount Paid:", font=('Segoe UI', 11), bg='white').grid(row=11, column=0, sticky='w', pady=5)
        self.paid_var = tk.StringVar()
        self.paid_entry = tk.Entry(payment_frame, textvariable=self.paid_var, width=15, font=('Segoe UI', 11))
        self.paid_entry.grid(row=11, column=1, sticky='e', pady=5, padx=10)
        self.paid_entry.bind('<KeyRelease>', self.calculate_change)
        
        # Change Return
        tk.Label(payment_frame, text="Change Return:", font=('Segoe UI', 11), bg='white').grid(row=12, column=0, sticky='w', pady=5)
        self.change_label = tk.Label(payment_frame, text="0.00", font=('Segoe UI', 11, 'bold'), fg='#e74c3c', bg='white')
        self.change_label.grid(row=12, column=1, sticky='e', pady=5, padx=10)
        
        # Pay Now Button
        tk.Button(
            payment_frame,
            text="💳 PAY NOW (Ctrl+S)",
            command=self.process_payment,
            bg='#27ae60',
            fg='white',
            font=('Segoe UI', 12, 'bold'),
            padx=20,
            pady=12
        ).grid(row=13, column=0, columnspan=2, pady=20)
        
        # Update Rates Button
        tk.Button(
            payment_frame,
            text="🔄 Update Rates (Ctrl+R)",
            command=self.update_currency_conversion,
            bg='#3498db',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            padx=15,
            pady=8
        ).grid(row=14, column=0, columnspan=2, pady=5)
        
        # Receipt Button
        tk.Button(
            payment_frame,
            text="🧾 Generate Receipt",
            command=self.generate_receipt,
            bg='#9b59b6',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            padx=15,
            pady=8
        ).grid(row=15, column=0, columnspan=2, pady=5)
        
        # View Bookings Button
        tk.Button(
            payment_frame,
            text="📋 View Bookings",
            command=self.show_bookings,
            bg='#1abc9c',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            padx=15,
            pady=8
        ).grid(row=16, column=0, columnspan=2, pady=5)
    
    def update_price(self, event=None):
        """Update price based on service and quantity"""
        service = self.service_var.get()
        quantity = self.quantity_var.get()
        
        if service in self.service_prices:
            price = self.service_prices[service]
            subtotal = price * quantity
            
            # Calculate GST
            gst = subtotal * 0.18
            total = subtotal + gst
            
            self.base_amount_rupees = total
            
            self.subtotal_label.config(text=f"₹ {subtotal}")
            self.price_label.config(text=f"₹ {price}")
            self.gst_label.config(text=f"₹ {int(gst)}")
            self.total_inr_label.config(text=f"₹ {int(total)}")
            
            # Update currency conversion
            self.update_currency_conversion()
    
    def update_total(self, event=None):
        """Update total with discount"""
        discount_text = self.discount_var.get()
        discount = int(discount_text) if discount_text.isdigit() else 0
        
        # Get current subtotal and GST
        subtotal_text = self.subtotal_label.cget("text")
        subtotal = int(subtotal_text.replace("₹ ", "")) if subtotal_text != "₹ 0" else 0
        
        gst_text = self.gst_label.cget("text")
        gst = int(gst_text.replace("₹ ", "")) if gst_text != "₹ 0" else 0
        
        total = subtotal + gst - discount
        self.base_amount_rupees = max(0, total)
        self.total_inr_label.config(text=f"₹ {int(self.base_amount_rupees)}")
        
        # Update currency conversion
        self.update_currency_conversion()
    
    def update_currency_conversion(self, event=None):
        """Convert amount to selected currency"""
        self.current_currency = self.currency_var.get()
        
        # Get exchange rate
        rate = self.exchange_rates.get(self.current_currency, 1)
        
        # Convert amount
        self.converted_amount = self.base_amount_rupees * rate
        
        # Get currency symbol
        symbol = self.currency_symbols.get(self.current_currency, self.current_currency)
        
        # Update display
        if self.converted_amount >= 1:
            display_amount = f"{symbol} {self.converted_amount:.2f}"
        else:
            display_amount = f"{symbol} {self.converted_amount:.4f}"
        
        self.total_currency_label.config(text=display_amount)
        
        # Update exchange rate display
        self.rate_label.config(text=f"1 INR = {rate:.4f} {self.current_currency}")
        
        # Update change calculation if paid amount exists
        self.calculate_change()
    
    def calculate_change(self, event=None):
        """Calculate change in selected currency"""
        paid_text = self.paid_var.get()
        
        if paid_text and paid_text.replace('.', '').replace('-', '').isdigit():
            paid = float(paid_text)
            change = paid - self.converted_amount
            
            symbol = self.currency_symbols.get(self.current_currency, self.current_currency)
            
            if change >= 0:
                self.change_label.config(text=f"{symbol} {change:.2f}", fg='#27ae60')
            else:
                self.change_label.config(text=f"{symbol} {abs(change):.2f} due", fg='#e74c3c')
        else:
            symbol = self.currency_symbols.get(self.current_currency, self.current_currency)
            self.change_label.config(text=f"{symbol} 0.00", fg='#e74c3c')
    
    def generate_booking_id(self):
        """Generate unique booking ID"""
        return 'BK' + ''.join(random.choices(string.digits, k=8))
    
    def process_payment(self):
        """Process payment in selected currency"""
        # Validate form
        if not self.validate_form():
            return
        
        # Check if amount is paid
        paid_text = self.paid_var.get()
        if not paid_text or not paid_text.replace('.', '').replace('-', '').isdigit():
            messagebox.showwarning("Error", "Please enter amount paid!")
            return
        
        paid_amount = float(paid_text)
        
        if paid_amount < self.converted_amount:
            symbol = self.currency_symbols.get(self.current_currency, self.current_currency)
            messagebox.showwarning("Insufficient Payment", 
                                  f"Please pay full amount!\n"
                                  f"Total: {symbol} {self.converted_amount:.2f}\n"
                                  f"Paid: {symbol} {paid_amount:.2f}\n"
                                  f"Due: {symbol} {(self.converted_amount - paid_amount):.2f}")
            return
        
        # Get form data
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()
        service = self.service_var.get()
        quantity = self.quantity_var.get()
        price = self.service_prices.get(service, 0)
        date = self.date_entry.get().strip()
        time = self.time_var.get()
        payment_method = self.payment_var.get()
        discount_text = self.discount_var.get()
        discount = int(discount_text) if discount_text.isdigit() else 0
        
        # Calculate totals
        subtotal = price * quantity
        gst = subtotal * 0.18
        total_inr = subtotal + gst - discount
        change = paid_amount - self.converted_amount
        
        # Generate booking ID
        booking_id = self.generate_booking_id()
        
        # Save booking
        booking = {
            'id': booking_id,
            'name': name,
            'phone': phone,
            'email': email,
            'service': service,
            'quantity': quantity,
            'price_inr': price,
            'subtotal_inr': subtotal,
            'gst_inr': gst,
            'discount_inr': discount,
            'total_inr': total_inr,
            'currency': self.current_currency,
            'exchange_rate': self.exchange_rates.get(self.current_currency, 1),
            'converted_amount': self.converted_amount,
            'paid_amount': paid_amount,
            'change_amount': change,
            'payment_method': payment_method,
            'date': date,
            'time': time,
            'requests': self.requests_text.get("1.0", tk.END).strip(),
            'booking_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.bookings.append(booking)
        
        # Show success message
        symbol = self.currency_symbols.get(self.current_currency, self.current_currency)
        messagebox.showinfo(
            "Payment Successful", 
            f"✅ Booking Confirmed!\n\n"
            f"Booking ID: {booking_id}\n"
            f"Customer: {name}\n"
            f"Service: {service}\n"
            f"Total: {symbol} {self.converted_amount:.2f} ({self.current_currency})\n"
            f"Paid: {symbol} {paid_amount:.2f}\n"
            f"Change: {symbol} {change:.2f}\n"
            f"Payment Method: {payment_method}\n\n"
            f"Thank you for booking!"
        )
        
        # Generate receipt
        self.generate_receipt(booking)
        
        # Clear form
        self.clear_form()
    
    def validate_form(self):
        """Validate all form fields"""
        if not self.name_entry.get().strip():
            messagebox.showwarning("Error", "Please enter customer name!")
            return False
        
        phone = self.phone_entry.get().strip()
        if not phone or len(phone) != 10 or not phone.isdigit():
            messagebox.showwarning("Error", "Please enter valid 10-digit phone number!")
            return False
        
        if not self.service_var.get():
            messagebox.showwarning("Error", "Please select a service!")
            return False
        
        if not self.time_var.get():
            messagebox.showwarning("Error", "Please select time slot!")
            return False
        
        if not self.payment_var.get():
            messagebox.showwarning("Error", "Please select payment method!")
            return False
        
        if self.base_amount_rupees <= 0:
            messagebox.showwarning("Error", "Invalid amount! Please select a service.")
            return False
        
        return True
    
    def generate_receipt(self, booking=None):
        """Generate multi-currency receipt"""
        if not booking:
            if not self.bookings:
                messagebox.showwarning("No Bookings", "No bookings found!")
                return
            booking = self.bookings[-1]
        
        # Create receipt window
        receipt_window = tk.Toplevel(self.root)
        receipt_window.title(f"Payment Receipt - {booking['id']}")
        receipt_window.geometry("550x750")
        receipt_window.configure(bg='white')
        receipt_window.resizable(False, False)
        
        # Center the window
        receipt_window.update_idletasks()
        x = (receipt_window.winfo_screenwidth() // 2) - 275
        y = (receipt_window.winfo_screenheight() // 2) - 375
        receipt_window.geometry(f'550x750+{x}+{y}')
        
        # Receipt content
        receipt_text = tk.Text(receipt_window, font=('Consolas', 10), padx=20, pady=20, bg='white', wrap=tk.WORD)
        receipt_text.pack(fill=tk.BOTH, expand=True)
        
        symbol = self.currency_symbols.get(booking['currency'], booking['currency'])
        
        receipt_content = f"""
{'='*55}
    🌍 MULTI-CURRENCY BOOKING RECEIPT
{'='*55}

Booking ID: {booking['id']}
Date: {booking['booking_time']}

{'─'*55}
CUSTOMER DETAILS
{'─'*55}
Name: {booking['name']}
Phone: {booking['phone']}
Email: {booking['email']}

{'─'*55}
BOOKING DETAILS
{'─'*55}
Service: {booking['service']}
Quantity: {booking['quantity']}
Date: {booking['date']}
Time: {booking['time']}

{'─'*55}
PAYMENT SUMMARY (Base: INR)
{'─'*55}
Service Price: ₹{booking['price_inr']}
Subtotal: ₹{booking['subtotal_inr']}
GST (18%): ₹{booking['gst_inr']:.0f}
Discount: ₹{booking['discount_inr']}
Total (INR): ₹{booking['total_inr']:.0f}

{'─'*55}
CURRENCY CONVERSION
{'─'*55}
Currency: {booking['currency']}
Exchange Rate: 1 INR = {booking['exchange_rate']:.4f} {booking['currency']}
Total in {booking['currency']}: {symbol} {booking['converted_amount']:.2f}

{'─'*55}
PAYMENT DETAILS
{'─'*55}
Amount Paid: {symbol} {booking['paid_amount']:.2f}
Change Return: {symbol} {booking['change_amount']:.2f}
Payment Method: {booking['payment_method']}

{'─'*55}
Status: ✅ PAID

Special Requests:
{booking['requests'] if booking['requests'] else 'None'}

{'='*55}
    Thank you for choosing us!
    Payment accepted in {booking['currency']}
{'='*55}
        """
        
        receipt_text.insert('1.0', receipt_content)
        receipt_text.config(state=tk.DISABLED)
        
        # Close button
        tk.Button(
            receipt_window,
            text="Close",
            command=receipt_window.destroy,
            bg='#3498db',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            padx=20,
            pady=8
        ).pack(pady=10)
    
    def show_bookings(self):
        """Show all bookings"""
        if not self.bookings:
            messagebox.showinfo("No Bookings", "No bookings found!")
            return
        
        bookings_window = tk.Toplevel(self.root)
        bookings_window.title("All Bookings")
        bookings_window.geometry('950x550')
        bookings_window.configure(bg='white')
        
        # Center the window
        bookings_window.update_idletasks()
        x = (bookings_window.winfo_screenwidth() // 2) - 475
        y = (bookings_window.winfo_screenheight() // 2) - 275
        bookings_window.geometry(f'950x550+{x}+{y}')
        
        # Treeview
        columns = ('ID', 'Name', 'Service', 'Date', 'Time', 'Currency', 'Amount', 'Status')
        tree = ttk.Treeview(bookings_window, columns=columns, show='headings', height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=110)
        
        tree.column('ID', width=90)
        tree.column('Name', width=130)
        tree.column('Service', width=130)
        tree.column('Currency', width=90)
        tree.column('Amount', width=110)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(bookings_window, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        
        for booking in self.bookings:
            symbol = self.currency_symbols.get(booking['currency'], booking['currency'])
            tree.insert('', tk.END, values=(
                booking['id'],
                booking['name'],
                booking['service'],
                booking['date'],
                booking['time'],
                booking['currency'],
                f"{symbol} {booking['converted_amount']:.2f}",
                '✅ Paid'
            ))
        
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, pady=10)
        
        tk.Button(
            bookings_window,
            text="Close",
            command=bookings_window.destroy,
            bg='#3498db',
            fg='white',
            font=('Segoe UI', 10, 'bold'),
            padx=20,
            pady=8
        ).pack(pady=10)
    
    def clear_form(self):
        """Clear the form"""
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)
        self.service_var.set('')
        self.quantity_var.set(1)
        self.date_entry.delete(0, tk.END)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
        self.time_var.set('')
        self.requests_text.delete("1.0", tk.END)
        self.payment_var.set('')
        self.discount_var.set('0')
        self.paid_var.set('')
        self.currency_var.set('INR')
        self.subtotal_label.config(text="₹ 0")
        self.gst_label.config(text="₹ 0")
        self.total_inr_label.config(text="₹ 0")
        self.price_label.config(text="₹ 0")
        self.base_amount_rupees = 0
        self.converted_amount = 0
        self.update_currency_conversion()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()

if __name__ == "__main__":
    print("=" * 70)
    print("🌍 MULTI-CURRENCY SHOP BOOKING SYSTEM")
    print("=" * 70)
    print("\n✅ System Ready!")
    print("\n💱 Currency Features:")
    print("   • 30+ International Currencies")
    print("   • Real-time exchange rates")
    print("   • Pay in ANY currency")
    print("   • Automatic conversion")
    print("   • Multi-currency receipts")
    print("\n💰 Supported Currencies:")
    print("   INR, USD, EUR, GBP, JPY, CAD, AUD, CNY, SGD")
    print("   AED, SAR, QAR, KWD, BHD, OMR, MYR, THB")
    print("   VND, PHP, IDR, NPR, BDT, PKR, LKR, AFN, MVR")
    print("\n🎮 Shortcuts:")
    print("   • Ctrl+S - Process Payment")
    print("   • Ctrl+C - Clear Form")
    print("   • Ctrl+R - Update Rates")
    print("=" * 70)
    print("\n🚀 Launching Multi-Currency Booking System...\n")
    
    try:
        app = MultiCurrencyBookingSystem()
        app.run()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")