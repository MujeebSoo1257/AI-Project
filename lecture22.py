import tkinter as tk
from datetime import datetime
import time

class DigitalClock:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Digital Clock")
        self.root.geometry("400x200")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)
        
        # Center window
        self.center_window()
        
        # Time label
        self.time_label = tk.Label(
            self.root,
            font=('DS-Digital', 60, 'bold'),
            fg='#00ff00',
            bg='#2c3e50'
        )
        self.time_label.pack(expand=True)
        
        # Date label
        self.date_label = tk.Label(
            self.root,
            font=('Arial', 14),
            fg='#ecf0f1',
            bg='#2c3e50'
        )
        self.date_label.pack()
        
        self.update_time()
        self.root.mainloop()
    
    def center_window(self):
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - 200
        y = (self.root.winfo_screenheight() // 2) - 100
        self.root.geometry(f'400x200+{x}+{y}')
    
    def update_time(self):
        current_time = datetime.now().strftime("%H:%M:%S")
        current_date = datetime.now().strftime("%A, %B %d, %Y")
        self.time_label.config(text=current_time)
        self.date_label.config(text=current_date)
        self.root.after(1000, self.update_time)

if __name__ == "__main__":
    print("🕐 Digital Clock Started")
    DigitalClock()