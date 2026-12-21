
import tkinter as tk
from tkinter import ttk, messagebox, colorchooser, filedialog
import sqlite3
import random
import colorsys
import json
from datetime import datetime
import math
import os

# ------------------- COLOR UTILITIES -------------------
class ColorUtils:
    """Color utilities for RGB tuple operations"""
    
    @staticmethod
    def rgb_to_hex(rgb):
        """Convert RGB tuple to hex color code"""
        return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
    
    @staticmethod
    def hex_to_rgb(hex_code):
        """Convert hex color code to RGB tuple"""
        hex_code = hex_code.lstrip('#')
        return tuple(int(hex_code[i:i+2], 16) for i in (0, 2, 4))
    
    @staticmethod
    def rgb_to_hsv(r, g, b):
        """Convert RGB to HSV"""
        r, g, b = r/255.0, g/255.0, b/255.0
        mx = max(r, g, b)
        mn = min(r, g, b)
        df = mx - mn
        
        if mx == mn:
            h = 0
        elif mx == r:
            h = (60 * ((g - b) / df) + 360) % 360
        elif mx == g:
            h = (60 * ((b - r) / df) + 120) % 360
        elif mx == b:
            h = (60 * ((r - g) / df) + 240) % 360
        else:
            h = 0
        
        s = 0 if mx == 0 else df / mx
        v = mx
        
        return h/360, s, v
    
    @staticmethod
    def hsv_to_rgb(h, s, v):
        """Convert HSV to RGB"""
        h = h * 360
        c = v * s
        x = c * (1 - abs((h / 60) % 2 - 1))
        m = v - c
        
        if 0 <= h < 60:
            r_prime, g_prime, b_prime = c, x, 0
        elif 60 <= h < 120:
            r_prime, g_prime, b_prime = x, c, 0
        elif 120 <= h < 180:
            r_prime, g_prime, b_prime = 0, c, x
        elif 180 <= h < 240:
            r_prime, g_prime, b_prime = 0, x, c
        elif 240 <= h < 300:
            r_prime, g_prime, b_prime = x, 0, c
        else:
            r_prime, g_prime, b_prime = c, 0, x
        
        return (int((r_prime + m) * 255), int((g_prime + m) * 255), int((b_prime + m) * 255))
    
    @staticmethod
    def get_brightness(rgb):
        """Calculate brightness of a color"""
        return (rgb[0] + rgb[1] + rgb[2]) / 3
    
    @staticmethod
    def get_contrast_color(rgb):
        """Return black or white based on background color"""
        return "black" if ColorUtils.get_brightness(rgb) > 128 else "white"

# ------------------- AI COLOR GENERATOR -------------------
class AIColorGenerator:
    """AI-powered color combination generator"""
    
    def __init__(self):
        self.color_utils = ColorUtils()
    
    def generate_monochromatic(self, base_color):
        """Generate monochromatic palette"""
        r, g, b = base_color
        colors = []
        for i in range(5):
            factor = 0.2 + (i * 0.2)
            colors.append((
                min(255, int(r * factor)),
                min(255, int(g * factor)),
                min(255, int(b * factor))
            ))
        return colors
    
    def generate_complementary(self, base_color):
        """Generate complementary palette"""
        r, g, b = base_color
        h, s, v = self.color_utils.rgb_to_hsv(r, g, b)
        comp_h = (h + 0.5) % 1.0
        comp_rgb = self.color_utils.hsv_to_rgb(comp_h, s, v)
        
        palette = [base_color, comp_rgb]
        for i in range(3):
            mix_r = (base_color[0] + comp_rgb[0]) // 2
            mix_g = (base_color[1] + comp_rgb[1]) // 2
            mix_b = (base_color[2] + comp_rgb[2]) // 2
            palette.append((mix_r, mix_g, mix_b))
        
        return palette[:5]
    
    def generate_analogous(self, base_color):
        """Generate analogous palette"""
        r, g, b = base_color
        h, s, v = self.color_utils.rgb_to_hsv(r, g, b)
        
        palette = []
        for i in range(-2, 3):
            new_h = (h + i * 0.0833) % 1.0
            rgb = self.color_utils.hsv_to_rgb(new_h, s, v)
            palette.append(rgb)
        
        return palette
    
    def generate_triadic(self, base_color):
        """Generate triadic palette"""
        r, g, b = base_color
        h, s, v = self.color_utils.rgb_to_hsv(r, g, b)
        
        palette = [base_color]
        for i in range(1, 4):
            new_h = (h + i * 0.333) % 1.0
            rgb = self.color_utils.hsv_to_rgb(new_h, s, v)
            palette.append(rgb)
        
        return palette[:5]
    
    def generate_tetradic(self, base_color):
        """Generate tetradic palette"""
        r, g, b = base_color
        h, s, v = self.color_utils.rgb_to_hsv(r, g, b)
        
        palette = [base_color]
        for i in range(1, 5):
            new_h = (h + i * 0.25) % 1.0
            rgb = self.color_utils.hsv_to_rgb(new_h, s, v)
            palette.append(rgb)
        
        return palette[:5]
    
    def generate_split_complementary(self, base_color):
        """Generate split complementary palette"""
        r, g, b = base_color
        h, s, v = self.color_utils.rgb_to_hsv(r, g, b)
        
        palette = [base_color]
        for offset in [0.4167, 0.5833]:
            new_h = (h + offset) % 1.0
            rgb = self.color_utils.hsv_to_rgb(new_h, s, v)
            palette.append(rgb)
        
        while len(palette) < 5:
            palette.append(palette[-1])
        
        return palette[:5]
    
    def ai_smart_palette(self, base_color):
        """AI decides best combination"""
        brightness = ColorUtils.get_brightness(base_color)
        
        if brightness > 200:
            return self.generate_complementary(base_color)
        elif brightness < 55:
            return self.generate_analogous(base_color)
        else:
            return self.generate_triadic(base_color)

# ------------------- SQL DATABASE -------------------
class DatabaseManager:
    """Handle all database operations"""
    
    def __init__(self):
        # Get the directory where the script is located
        script_dir = os.path.dirname(os.path.abspath(__file__))
        db_path = os.path.join(script_dir, 'color_palettes.db')
        self.conn = sqlite3.connect(db_path)
        self.create_tables()
    
    def create_tables(self):
        """Create database tables"""
        cursor = self.conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS palettes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                mode TEXT,
                colors TEXT,
                date TEXT,
                favorite INTEGER DEFAULT 0
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS color_stats (
                color_hex TEXT PRIMARY KEY,
                count INTEGER DEFAULT 1,
                last_used TEXT
            )
        ''')
        
        self.conn.commit()
    
    def save_palette(self, name, mode, colors):
        """Save a color palette to database"""
        cursor = self.conn.cursor()
        colors_json = json.dumps(colors)
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            "INSERT INTO palettes (name, mode, colors, date) VALUES (?, ?, ?, ?)",
            (name, mode, colors_json, date)
        )
        self.conn.commit()
        return cursor.lastrowid
    
    def get_all_palettes(self):
        """Get all saved palettes"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM palettes ORDER BY date DESC")
        return cursor.fetchall()
    
    def get_favorite_palettes(self):
        """Get favorite palettes only"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM palettes WHERE favorite = 1 ORDER BY date DESC")
        return cursor.fetchall()
    
    def delete_palette(self, palette_id):
        """Delete a palette by ID"""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM palettes WHERE id = ?", (palette_id,))
        self.conn.commit()
    
    def toggle_favorite(self, palette_id, favorite):
        """Toggle favorite status"""
        cursor = self.conn.cursor()
        cursor.execute("UPDATE palettes SET favorite = ? WHERE id = ?", (favorite, palette_id))
        self.conn.commit()
    
    def update_color_stat(self, color_hex):
        """Update color usage statistics"""
        cursor = self.conn.cursor()
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        cursor.execute("SELECT count FROM color_stats WHERE color_hex = ?", (color_hex,))
        result = cursor.fetchone()
        
        if result:
            cursor.execute(
                "UPDATE color_stats SET count = count + 1, last_used = ? WHERE color_hex = ?",
                (now, color_hex)
            )
        else:
            cursor.execute(
                "INSERT INTO color_stats (color_hex, count, last_used) VALUES (?, 1, ?)",
                (color_hex, now)
            )
        
        self.conn.commit()
    
    def get_popular_colors(self, limit=10):
        """Get most used colors"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT color_hex, count FROM color_stats ORDER BY count DESC LIMIT ?", (limit,))
        return cursor.fetchall()
    
    def get_total_palettes(self):
        """Get total number of saved palettes"""
        cursor = self.conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM palettes")
        return cursor.fetchone()[0]
    
    def close(self):
        """Close database connection"""
        self.conn.close()

# ------------------- MAIN APPLICATION -------------------
class ColorDashboardApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎨 AI Color Combination Dashboard")
        self.root.geometry("1400x800")
        self.root.configure(bg='#f0f0f0')
        
        # Initialize components
        self.db = DatabaseManager()
        self.ai_gen = AIColorGenerator()
        self.color_utils = ColorUtils()
        
        # Current state
        self.current_palette = None
        self.current_mode = None
        self.selected_palette_id = None
        
        # Create UI
        self.create_menu()
        self.create_widgets()
        self.load_saved_palettes()
        
        # Center window
        self.center_window()
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
    
    def create_menu(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Export Palette", command=self.export_palette)
        file_menu.add_command(label="Import Palette", command=self.import_palette)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_closing)
        
        # View menu
        view_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="View", menu=view_menu)
        view_menu.add_command(label="Refresh All", command=self.refresh_all)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="Instructions", command=self.show_instructions)
        help_menu.add_command(label="About", command=self.show_about)
    
    def create_widgets(self):
        """Create all UI widgets"""
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left Panel - Controls
        left_panel = tk.Frame(main_frame, bg='white', relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.Y, padx=5, pady=5)
        
        # Title
        title_label = tk.Label(left_panel, text="🎨 AI Color Generator", 
                               font=("Arial", 16, "bold"), bg='white', fg='#2c3e50')
        title_label.pack(pady=10)
        
        # Base Color Selection
        color_frame = tk.LabelFrame(left_panel, text="Base Color", font=("Arial", 12, "bold"), 
                                     bg='white', fg='#2c3e50', padx=10, pady=10)
        color_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.base_color_label = tk.Label(color_frame, text="Current Color", bg='white')
        self.base_color_label.pack(pady=5)
        
        self.color_preview = tk.Label(color_frame, bg='#667eea', width=20, height=5, relief=tk.SUNKEN)
        self.color_preview.pack(pady=5)
        
        self.rgb_label = tk.Label(color_frame, text="RGB: (102, 126, 234)", bg='white', font=("Courier", 10))
        self.rgb_label.pack(pady=5)
        
        btn_frame = tk.Frame(color_frame, bg='white')
        btn_frame.pack(pady=10)
        
        tk.Button(btn_frame, text="Choose Color", command=self.choose_color, 
                 bg='#667eea', fg='white', padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="Random Color", command=self.random_color, 
                 bg='#764ba2', fg='white', padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        
        # Harmony Mode Selection
        mode_frame = tk.LabelFrame(left_panel, text="Color Harmony", font=("Arial", 12, "bold"),
                                    bg='white', fg='#2c3e50', padx=10, pady=10)
        mode_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.mode_var = tk.StringVar(value="AI Smart Mode")
        modes = ["AI Smart Mode", "Monochromatic", "Complementary", "Analogous", "Triadic", "Tetradic", "Split Complementary"]
        
        for mode in modes:
            tk.Radiobutton(mode_frame, text=mode, variable=self.mode_var, value=mode,
                          bg='white', font=("Arial", 10)).pack(anchor=tk.W, pady=2)
        
        # Generate Button
        generate_btn = tk.Button(left_panel, text="🎨 Generate Palette", command=self.generate_palette,
                 bg='#667eea', fg='white', font=("Arial", 12, "bold"), padx=20, pady=10)
        generate_btn.pack(pady=20, padx=20, fill=tk.X)
        
        # Save Palette Section
        save_frame = tk.LabelFrame(left_panel, text="Save Palette", font=("Arial", 12, "bold"),
                                    bg='white', fg='#2c3e50', padx=10, pady=10)
        save_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(save_frame, text="Palette Name:", bg='white').pack(anchor=tk.W)
        self.palette_name_entry = tk.Entry(save_frame, font=("Arial", 10))
        self.palette_name_entry.pack(fill=tk.X, pady=5)
        
        tk.Button(save_frame, text="💾 Save to Database", command=self.save_current_palette,
                 bg='#2ecc71', fg='white', padx=20, pady=5).pack(pady=10, fill=tk.X)
        
        # Stats
        stats_frame = tk.LabelFrame(left_panel, text="Database Stats", font=("Arial", 12, "bold"),
                                     bg='white', fg='#2c3e50', padx=10, pady=10)
        stats_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.stats_label = tk.Label(stats_frame, text="Total Palettes: 0", bg='white', font=("Arial", 10))
        self.stats_label.pack()
        
        # Right Panel - Display Area
        right_panel = tk.Frame(main_frame, bg='white', relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Tab Control
        self.notebook = ttk.Notebook(right_panel)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Current Palette Tab
        self.current_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.current_tab, text="🎨 Current Palette")
        
        # Saved Palettes Tab
        self.saved_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.saved_tab, text="📚 Saved Palettes")
        
        # Popular Colors Tab
        self.popular_tab = tk.Frame(self.notebook, bg='white')
        self.notebook.add(self.popular_tab, text="🔥 Popular Colors")
        
        # Create color display area in current tab
        self.color_frames = []
        colors_container = tk.Frame(self.current_tab, bg='white')
        colors_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        for i in range(5):
            frame = tk.Frame(colors_container, bg='white', relief=tk.RAISED, bd=2)
            frame.pack(side=tk.LEFT, expand=True, fill=tk.BOTH, padx=5, pady=5)
            
            color_label = tk.Label(frame, bg='gray', height=15)
            color_label.pack(fill=tk.BOTH, expand=True)
            
            rgb_text = tk.Label(frame, text="RGB: (0,0,0)", bg='white', font=("Courier", 10))
            rgb_text.pack(pady=5)
            
            hex_text = tk.Label(frame, text="HEX: #000000", bg='white', font=("Courier", 10))
            hex_text.pack(pady=5)
            
            self.color_frames.append({
                'frame': frame,
                'color_label': color_label,
                'rgb_text': rgb_text,
                'hex_text': hex_text
            })
        
        # Info label
        self.info_label = tk.Label(self.current_tab, text="Click 'Generate Palette' to start", 
                                   bg='white', fg='#666', font=("Arial", 10))
        self.info_label.pack(pady=10)
        
        # Saved Palettes List
        self.create_saved_palettes_tab()
        
        # Popular Colors Tab
        self.create_popular_colors_tab()
        
        # Set initial base color
        self.base_color = (102, 126, 234)
        self.update_color_preview()
        
        # Update stats
        self.update_stats()
    
    def create_saved_palettes_tab(self):
        """Create saved palettes list in the saved tab"""
        # Treeview for saved palettes
        columns = ('ID', 'Name', 'Mode', 'Date', 'Favorite')
        self.tree = ttk.Treeview(self.saved_tab, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=150)
        
        self.tree.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(self.saved_tab, orient=tk.VERTICAL, command=self.tree.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Bind selection event
        self.tree.bind('<<TreeviewSelect>>', self.on_palette_select)
        
        # Buttons frame
        btn_frame = tk.Frame(self.saved_tab, bg='white')
        btn_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Button(btn_frame, text="⭐ Toggle Favorite", command=self.toggle_favorite,
                 bg='#f39c12', fg='white', padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="🗑️ Delete Palette", command=self.delete_palette,
                 bg='#e74c3c', fg='white', padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="🎨 Apply Palette", command=self.apply_selected_palette,
                 bg='#3498db', fg='white', padx=10, pady=5).pack(side=tk.LEFT, padx=5)
        tk.Button(btn_frame, text="🔄 Refresh", command=self.refresh_palettes,
                 bg='#95a5a6', fg='white', padx=10, pady=5).pack(side=tk.LEFT, padx=5)
    
    def create_popular_colors_tab(self):
        """Create popular colors display in the popular tab"""
        # Create canvas with scrollbar for popular colors
        canvas_frame = tk.Frame(self.popular_tab, bg='white')
        canvas_frame.pack(fill=tk.BOTH, expand=True)
        
        self.popular_canvas = tk.Canvas(canvas_frame, bg='white')
        scrollbar = ttk.Scrollbar(canvas_frame, orient=tk.VERTICAL, command=self.popular_canvas.yview)
        self.popular_canvas.configure(yscrollcommand=scrollbar.set)
        
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.popular_canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        self.popular_colors_frame = tk.Frame(self.popular_canvas, bg='white')
        self.popular_canvas.create_window((0, 0), window=self.popular_colors_frame, anchor="nw")
        
        self.popular_colors_frame.bind("<Configure>", lambda e: self.popular_canvas.configure(scrollregion=self.popular_canvas.bbox("all")))
        
        self.refresh_popular_colors()
    
    def choose_color(self):
        """Open color chooser dialog"""
        color = colorchooser.askcolor(title="Choose Base Color", color=self.color_utils.rgb_to_hex(self.base_color))
        if color and color[1]:
            self.base_color = self.color_utils.hex_to_rgb(color[1])
            self.update_color_preview()
    
    def random_color(self):
        """Generate random base color"""
        self.base_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        self.update_color_preview()
    
    def update_color_preview(self):
        """Update color preview display"""
        hex_color = self.color_utils.rgb_to_hex(self.base_color)
        self.color_preview.config(bg=hex_color)
        self.rgb_label.config(text=f"RGB: {self.base_color}")
        
        # Update base color label
        contrast_color = self.color_utils.get_contrast_color(self.base_color)
        self.base_color_label.config(text=f"Base Color: {hex_color}", fg=contrast_color, bg=hex_color)
    
    def generate_palette(self):
        """Generate color palette based on selected mode"""
        mode_map = {
            "AI Smart Mode": self.ai_gen.ai_smart_palette,
            "Monochromatic": self.ai_gen.generate_monochromatic,
            "Complementary": self.ai_gen.generate_complementary,
            "Analogous": self.ai_gen.generate_analogous,
            "Triadic": self.ai_gen.generate_triadic,
            "Tetradic": self.ai_gen.generate_tetradic,
            "Split Complementary": self.ai_gen.generate_split_complementary
        }
        
        mode = self.mode_var.get()
        generate_func = mode_map.get(mode, self.ai_gen.ai_smart_palette)
        
        self.current_palette = generate_func(self.base_color)
        self.current_mode = mode
        
        # Update display
        for i, color in enumerate(self.current_palette):
            if i < len(self.color_frames):
                hex_color = self.color_utils.rgb_to_hex(color)
                self.color_frames[i]['color_label'].config(bg=hex_color)
                self.color_frames[i]['rgb_text'].config(text=f"RGB: {color}")
                self.color_frames[i]['hex_text'].config(text=f"HEX: {hex_color}")
        
        # Update info label
        self.info_label.config(text=f"Palette generated using {mode} mode!")
        
        # Set default palette name
        self.palette_name_entry.delete(0, tk.END)
        self.palette_name_entry.insert(0, f"{mode}_{datetime.now().strftime('%Y%m%d_%H%M%S')}")
        
        # Update color statistics
        for color in self.current_palette:
            self.db.update_color_stat(self.color_utils.rgb_to_hex(color))
        
        # Refresh popular colors
        self.refresh_popular_colors()
    
    def save_current_palette(self):
        """Save current palette to database"""
        if self.current_palette:
            name = self.palette_name_entry.get().strip()
            if not name:
                messagebox.showwarning("Warning", "Please enter a palette name!")
                return
            
            colors_hex = [self.color_utils.rgb_to_hex(c) for c in self.current_palette]
            self.db.save_palette(name, self.current_mode, colors_hex)
            messagebox.showinfo("Success", f"Palette '{name}' saved successfully!")
            self.refresh_palettes()
            self.update_stats()
        else:
            messagebox.showwarning("Warning", "No palette to save! Generate a palette first.")
    
    def load_saved_palettes(self):
        """Load saved palettes into treeview"""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Load palettes
        palettes = self.db.get_all_palettes()
        for palette in palettes:
            fav_text = "⭐" if palette[5] else ""
            self.tree.insert('', tk.END, values=(palette[0], palette[1], palette[2], palette[3], fav_text), iid=str(palette[0]))
    
    def refresh_palettes(self):
        """Refresh the palettes list"""
        self.load_saved_palettes()
    
    def refresh_all(self):
        """Refresh all components"""
        self.refresh_palettes()
        self.refresh_popular_colors()
        self.update_stats()
        messagebox.showinfo("Refresh", "All data refreshed successfully!")
    
    def on_palette_select(self, event):
        """Handle palette selection"""
        selection = self.tree.selection()
        if selection:
            self.selected_palette_id = selection[0]
    
    def toggle_favorite(self):
        """Toggle favorite status of selected palette"""
        if hasattr(self, 'selected_palette_id') and self.selected_palette_id:
            palette_id = int(self.selected_palette_id)
            # Get current favorite status
            palettes = self.db.get_all_palettes()
            for p in palettes:
                if p[0] == palette_id:
                    new_fav = 0 if p[5] else 1
                    self.db.toggle_favorite(palette_id, new_fav)
                    break
            self.refresh_palettes()
            messagebox.showinfo("Success", "Favorite status updated!")
        else:
            messagebox.showwarning("Warning", "Please select a palette first!")
    
    def delete_palette(self):
        """Delete selected palette"""
        if hasattr(self, 'selected_palette_id') and self.selected_palette_id:
            if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this palette?"):
                self.db.delete_palette(int(self.selected_palette_id))
                self.selected_palette_id = None
                self.refresh_palettes()
                self.update_stats()
                messagebox.showinfo("Success", "Palette deleted successfully!")
        else:
            messagebox.showwarning("Warning", "Please select a palette first!")
    
    def apply_selected_palette(self):
        """Apply selected palette to current view"""
        if hasattr(self, 'selected_palette_id') and self.selected_palette_id:
            palettes = self.db.get_all_palettes()
            for p in palettes:
                if p[0] == int(self.selected_palette_id):
                    colors = json.loads(p[3])
                    rgb_colors = [self.color_utils.hex_to_rgb(c) for c in colors]
                    self.current_palette = rgb_colors
                    self.current_mode = p[2]
                    
                    # Update display
                    for i, color in enumerate(self.current_palette):
                        if i < len(self.color_frames):
                            hex_color = self.color_utils.rgb_to_hex(color)
                            self.color_frames[i]['color_label'].config(bg=hex_color)
                            self.color_frames[i]['rgb_text'].config(text=f"RGB: {color}")
                            self.color_frames[i]['hex_text'].config(text=f"HEX: {hex_color}")
                    
                    self.info_label.config(text=f"Loaded palette: {p[1]} ({p[2]})")
                    self.notebook.select(0)  # Switch to current palette tab
                    break
        else:
            messagebox.showwarning("Warning", "Please select a palette first!")
    
    def refresh_popular_colors(self):
        """Refresh popular colors display"""
        # Clear existing widgets
        for widget in self.popular_colors_frame.winfo_children():
            widget.destroy()
        
        popular = self.db.get_popular_colors(12)
        
        if popular:
            # Create grid
            rows = 3
            cols = 4
            for idx, (color_hex, count) in enumerate(popular):
                row = idx // cols
                col = idx % cols
                
                frame = tk.Frame(self.popular_colors_frame, bg='white', relief=tk.RAISED, bd=1)
                frame.grid(row=row, column=col, padx=10, pady=10, sticky='nsew')
                
                # Color preview
                color_label = tk.Label(frame, bg=color_hex, height=8, width=20)
                color_label.pack(fill=tk.BOTH, expand=True)
                
                # Color info
                info_frame = tk.Frame(frame, bg='white')
                info_frame.pack(fill=tk.X, pady=5)
                
                tk.Label(info_frame, text=color_hex, bg='white', font=("Courier", 10)).pack()
                tk.Label(info_frame, text=f"Used: {count}x", bg='white', font=("Arial", 9)).pack()
            
            # Configure grid weights
            for i in range(rows):
                self.popular_colors_frame.grid_rowconfigure(i, weight=1)
            for i in range(cols):
                self.popular_colors_frame.grid_columnconfigure(i, weight=1)
            
            # Update canvas scroll region
            self.popular_colors_frame.update_idletasks()
            self.popular_canvas.configure(scrollregion=self.popular_canvas.bbox("all"))
        else:
            tk.Label(self.popular_colors_frame, text="No color statistics yet. Generate some palettes!", 
                    bg='white', font=("Arial", 12)).pack(expand=True)
    
    def export_palette(self):
        """Export current palette to file"""
        if self.current_palette:
            file_path = filedialog.asksaveasfilename(
                defaultextension=".json",
                filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
            )
            if file_path:
                export_data = {
                    "name": self.palette_name_entry.get(),
                    "mode": self.current_mode,
                    "colors": [self.color_utils.rgb_to_hex(c) for c in self.current_palette],
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                with open(file_path, 'w') as f:
                    json.dump(export_data, f, indent=2)
                messagebox.showinfo("Success", "Palette exported successfully!")
        else:
            messagebox.showwarning("Warning", "No palette to export!")
    
    def import_palette(self):
        """Import palette from file"""
        file_path = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        if file_path:
            try:
                with open(file_path, 'r') as f:
                    import_data = json.load(f)
                
                colors = [self.color_utils.hex_to_rgb(c) for c in import_data['colors']]
                self.current_palette = colors
                self.current_mode = import_data['mode']
                self.palette_name_entry.delete(0, tk.END)
                self.palette_name_entry.insert(0, import_data['name'])
                
                # Update display
                for i, color in enumerate(self.current_palette):
                    if i < len(self.color_frames):
                        hex_color = self.color_utils.rgb_to_hex(color)
                        self.color_frames[i]['color_label'].config(bg=hex_color)
                        self.color_frames[i]['rgb_text'].config(text=f"RGB: {color}")
                        self.color_frames[i]['hex_text'].config(text=f"HEX: {hex_color}")
                
                self.info_label.config(text=f"Imported palette: {import_data['name']}")
                messagebox.showinfo("Success", "Palette imported successfully!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to import palette: {str(e)}")
    
    def update_stats(self):
        """Update database statistics display"""
        total = self.db.get_total_palettes()
        self.stats_label.config(text=f"Total Palettes: {total}")
    
    def show_about(self):
        """Show about dialog"""
        about_text = """🎨 AI Color Combination Dashboard
Version 1.0

A powerful color palette generator using AI color theory.

Features:
• 7 AI Color Harmony Modes
• SQL Database Storage
• Palette Management
• Color Usage Analytics
• Export/Import Functionality

All colors stored as RGB tuples for maximum compatibility.

Created with Python Tkinter"""
        
        messagebox.showinfo("About", about_text)
    
    def show_instructions(self):
        """Show instructions"""
        instructions = """How to Use:

1. Choose a base color using:
   - 'Choose Color' button for color picker
   - 'Random Color' button for random generation

2. Select a color harmony mode:
   - AI Smart Mode (recommended)
   - Monochromatic
   - Complementary
   - Analogous
   - Triadic
   - Tetradic
   - Split Complementary

3. Click 'Generate Palette' to create 5 colors

4. Save palettes:
   - Enter a name for your palette
   - Click 'Save to Database'

5. Manage saved palettes in 'Saved Palettes' tab:
   - Toggle favorite status
   - Delete unwanted palettes
   - Apply saved palettes

6. View popular colors in 'Popular Colors' tab

Tips:
• Use AI Smart Mode for intelligent color suggestions
• Favorite important palettes for quick access
• Export palettes to share with others
• Import JSON files to load external palettes"""
        
        messagebox.showinfo("Instructions", instructions)
    
    def on_closing(self):
        """Handle window closing event"""
        if messagebox.askokcancel("Quit", "Do you want to quit?"):
            self.db.close()
            self.root.destroy()

# ------------------- RUN APPLICATION -------------------
if __name__ == "__main__":
    try:
        root = tk.Tk()
        app = ColorDashboardApp(root)
        root.protocol("WM_DELETE_WINDOW", app.on_closing)
        root.mainloop()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")