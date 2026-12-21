
import tkinter as tk
import math
import random
from datetime import datetime

# ============================================
# TUPLE DATA - Each tuple = one animated circle
# Format: (R, G, B, X_norm, Y_norm, radius, speedX, speedY, orbit_size)
# ============================================

CIRCLE_TUPLES = [
    # Vibrant primary colors
    (255, 80, 120, 0.25, 0.45, 28, 0.9, 1.2, 38),
    (80, 210, 255, 0.70, 0.55, 34, 1.3, 0.7, 45),
    (255, 215, 80, 0.50, 0.80, 22, 0.6, 1.4, 30),
    (180, 130, 255, 0.35, 0.25, 40, 0.4, 0.9, 52),
    (80, 255, 160, 0.82, 0.30, 26, 1.5, 1.1, 42),
    (255, 100, 200, 0.12, 0.70, 30, 1.0, 0.5, 35),
    (60, 180, 220, 0.60, 0.92, 18, 1.8, 1.6, 28),
    (255, 140, 70, 0.48, 0.18, 33, 0.7, 1.3, 48),
    (210, 240, 90, 0.88, 0.68, 21, 1.1, 0.8, 32),
    (170, 90, 250, 0.20, 0.88, 36, 1.4, 0.6, 55),
    (100, 220, 200, 0.55, 0.35, 24, 0.5, 1.7, 40),
    (250, 160, 60, 0.77, 0.73, 29, 1.2, 1.1, 37),
    (200, 70, 130, 0.40, 0.62, 31, 0.8, 1.5, 44),
    (70, 200, 240, 0.93, 0.45, 19, 1.9, 0.4, 26),
    (255, 220, 150, 0.30, 0.92, 27, 0.3, 1.2, 33),
    (130, 80, 210, 0.68, 0.15, 35, 1.6, 0.9, 50),
    (240, 130, 90, 0.45, 0.50, 42, 0.75, 0.95, 60),
    (80, 240, 130, 0.86, 0.86, 23, 1.3, 1.4, 36),
]

EXTRA_TUPLES = [
    (255, 99, 71, 0.15, 0.35, 12, 2.1, 1.8, 20),
    (135, 206, 250, 0.92, 0.22, 14, 1.5, 2.3, 22),
    (255, 182, 193, 0.55, 0.15, 16, 0.9, 1.9, 25),
    (147, 112, 219, 0.44, 0.78, 15, 2.0, 1.2, 24),
    (255, 165, 0, 0.79, 0.49, 13, 1.7, 1.3, 21),
    (50, 205, 50, 0.33, 0.66, 17, 1.2, 2.0, 27),
]

class AnimatedCircle:
    """Circle class - pure tuple-driven animation"""
    
    def __init__(self, tuple_data):
        # Extract values from tuple
        self.r, self.g, self.b = tuple_data[0], tuple_data[1], tuple_data[2]
        self.base_x_norm = tuple_data[3]
        self.base_y_norm = tuple_data[4]
        self.radius = tuple_data[5]
        self.speed_x = tuple_data[6]
        self.speed_y = tuple_data[7]
        self.orbit_mag = tuple_data[8]
        
        # Unique phases for movement
        self.phase_x = (self.base_x_norm * 10 + self.radius) % (math.pi * 2)
        self.phase_y = (self.base_y_norm * 8 + self.speed_x) % (math.pi * 2)
        
        # Pulsation parameters
        self.pulse_speed = 2.0 + (self.speed_x * 0.3)
        self.pulse_offset = (self.base_x_norm * math.pi * 2)
    
    def get_position(self, time_sec, width, height):
        """Calculate current position using sine waves"""
        base_x = self.base_x_norm * width
        base_y = self.base_y_norm * height
        
        # Organic circular/elliptical motion
        offset_x = math.sin(time_sec * self.speed_x + self.phase_x) * self.orbit_mag
        offset_y = math.cos(time_sec * self.speed_y + self.phase_y) * self.orbit_mag
        
        final_x = base_x + offset_x
        final_y = base_y + offset_y
        
        # Keep circles within bounds
        margin = self.radius + 5
        final_x = max(margin, min(final_x, width - margin))
        final_y = max(margin, min(final_y, height - margin))
        
        return (final_x, final_y)
    
    def get_pulse(self, time_sec):
        """Get pulsation scale factor"""
        pulse = math.sin(time_sec * self.pulse_speed + self.pulse_offset) * 0.15
        return 1.0 + pulse
    
    def get_color(self, time_sec):
        """Get animated color (subtle breathing effect)"""
        breath = 0.7 + 0.3 * math.sin(time_sec * 1.2 + self.phase_x)
        return (
            min(255, int(self.r * breath)),
            min(255, int(self.g * breath * 0.85)),
            min(255, int(self.b * breath))
        )


class GPUGraphicsCard:
    """Main application - Tkinter Graphics Card Animation"""
    
    def __init__(self):
        # Create main window
        self.root = tk.Tk()
        self.root.title("TUPLE CIRCLE GPU - Graphics Card Animation")
        self.root.configure(bg='#0a0f1e')
        self.root.geometry("1100x700")
        self.root.minsize(800, 550)
        
        # Canvas dimensions
        self.width = 1000
        self.height = 580
        
        # Create outer card frame
        self.card_frame = tk.Frame(
            self.root,
            bg='#0e1628',
            relief=tk.RAISED,
            bd=2,
            highlightbackground='#3a7ca5',
            highlightthickness=2
        )
        self.card_frame.pack(padx=20, pady=20, expand=True, fill=tk.BOTH)
        
        # Header section
        self.create_header()
        
        # Canvas for drawing
        self.canvas = tk.Canvas(
            self.card_frame,
            width=self.width,
            height=self.height,
            bg='#010514',
            highlightthickness=0,
            bd=0
        )
        self.canvas.pack(pady=12, padx=12, expand=True, fill=tk.BOTH)
        
        # Status bar
        self.create_status_bar()
        
        # Create all circles from tuples
        self.circles = []
        for t in CIRCLE_TUPLES:
            self.circles.append(AnimatedCircle(t))
        for t in EXTRA_TUPLES:
            self.circles.append(AnimatedCircle(t))
        
        # Animation state
        self.time = 0.0
        self.last_time = datetime.now()
        self.frame_count = 0
        self.fps_update_time = datetime.now()
        self.current_fps = 60
        
        # Flag for background
        self.background_drawn = False
        
        # Start animation
        self.animate()
        
        # Bind events
        self.canvas.bind('<Configure>', self.on_resize)
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
    
    def create_header(self):
        """Create header with title and stats"""
        header = tk.Frame(self.card_frame, bg='#0e1628')
        header.pack(fill=tk.X, padx=15, pady=(12, 5))
        
        # Title with icon
        title = tk.Label(
            header,
            text="TUPLE CIRCLE GPU",
            font=('Segoe UI', 20, 'bold'),
            fg='#7df9ff',
            bg='#0e1628'
        )
        title.pack(side=tk.LEFT)
        
        # Tuple badge
        badge = tk.Label(
            header,
            text="(r, g, b, x, y, rad, spdX, spdY, orbit)",
            font=('Consolas', 9),
            fg='#5bc0ff',
            bg='#0a1220',
            padx=10,
            pady=3,
            relief=tk.SUNKEN,
            bd=1
        )
        badge.pack(side=tk.LEFT, padx=(15, 0))
        
        # Stats panel
        stats = tk.Frame(header, bg='#0a1220', relief=tk.SUNKEN, bd=1)
        stats.pack(side=tk.RIGHT)
        
        # Circle count
        circle_count = len(self.circles) if hasattr(self, 'circles') else 24
        self.count_label = tk.Label(
            stats,
            text=f"● {circle_count}",
            font=('Consolas', 12, 'bold'),
            fg='#7df9ff',
            bg='#0a1220',
            padx=10,
            pady=3
        )
        self.count_label.pack(side=tk.LEFT)
        
        tk.Label(stats, text="|", fg='#2c5f8a', bg='#0a1220', padx=3).pack(side=tk.LEFT)
        
        # Tuple mode
        tk.Label(
            stats,
            text="TUPLE_DRIVEN",
            font=('Consolas', 10),
            fg='#80b4e6',
            bg='#0a1220',
            padx=10,
            pady=3
        ).pack(side=tk.LEFT)
        
        tk.Label(stats, text="|", fg='#2c5f8a', bg='#0a1220', padx=3).pack(side=tk.LEFT)
        
        # FPS counter
        self.fps_label = tk.Label(
            stats,
            text="FPS: --",
            font=('Consolas', 10, 'bold'),
            fg='#7df9ff',
            bg='#0a1220',
            padx=10,
            pady=3
        )
        self.fps_label.pack(side=tk.LEFT)
    
    def create_status_bar(self):
        """Create bottom status bar"""
        status = tk.Frame(self.card_frame, bg='#0a1220', height=32)
        status.pack(fill=tk.X, padx=15, pady=(5, 12))
        status.pack_propagate(False)
        
        # Left side - tuple hint
        hint = tk.Label(
            status,
            text="TUPLE DATABASE | Each circle = ONE tuple | Motion = Sine waves",
            font=('Consolas', 9),
            fg='#5f8bb3',
            bg='#0a1220'
        )
        hint.pack(side=tk.LEFT, padx=8)
        
        # Right side - time display
        self.time_label = tk.Label(
            status,
            text="time: 0.00s",
            font=('Consolas', 9),
            fg='#5f8bb3',
            bg='#0a1220'
        )
        self.time_label.pack(side=tk.RIGHT, padx=8)
    
    def draw_background(self):
        """Draw gradient background and tech grid"""
        w, h = self.width, self.height
        
        # Clear existing background
        self.canvas.delete('bg')
        self.canvas.delete('grid')
        
        # Gradient background (line by line for smooth effect)
        for y in range(h):
            ratio = y / h if h > 0 else 0
            r = int(1 + ratio * 10)
            g = int(3 + ratio * 12)
            b = int(15 + ratio * 18)
            # Ensure values are within 0-255
            r = min(255, max(0, r))
            g = min(255, max(0, g))
            b = min(255, max(0, b))
            color = f'#{r:02x}{g:02x}{b:02x}'
            self.canvas.create_line(0, y, w, y, fill=color, tags='bg')
        
        # Grid pattern
        for x in range(0, w, 45):
            self.canvas.create_line(x, 0, x, h, fill='#1a3a5a', width=1, tags='grid')
        for y in range(0, h, 45):
            self.canvas.create_line(0, y, w, y, fill='#1a3a5a', width=1, tags='grid')
        
        # Center crosshair
        self.canvas.create_line(w//2, 0, w//2, h, fill='#2a5a8a', width=1, tags='grid', dash=(4, 4))
        self.canvas.create_line(0, h//2, w, h//2, fill='#2a5a8a', width=1, tags='grid', dash=(4, 4))
        
        self.background_drawn = True
    
    def draw_circle(self, x, y, radius, r, g, b, pulse):
        """Draw a single circle with glow effect"""
        actual_r = max(3, int(radius * pulse))
        
        # Draw layered circles for glow effect
        step = max(1, actual_r // 6)
        for i in range(actual_r, 0, -step):
            intensity = 0.25 + (i / actual_r) * 0.75
            cr = min(255, int(r * intensity))
            cg = min(255, int(g * intensity))
            cb = min(255, int(b * intensity))
            color = f'#{cr:02x}{cg:02x}{cb:02x}'
            
            self.canvas.create_oval(
                x - i, y - i, x + i, y + i,
                outline='', fill=color, tags='circle'
            )
        
        # Bright core
        core = max(2, actual_r // 4)
        self.canvas.create_oval(
            x - core, y - core, x + core, y + core,
            fill='#ffffff', outline='', tags='circle'
        )
        
        # Outer ring
        if actual_r > 0:
            self.canvas.create_oval(
                x - actual_r - 1, y - actual_r - 1,
                x + actual_r + 1, y + actual_r + 1,
                outline=f'#{r:02x}{g:02x}{b:02x}', width=2, tags='circle'
            )
        
        # Inner ring
        if actual_r > 3:
            self.canvas.create_oval(
                x - actual_r + 3, y - actual_r + 3,
                x + actual_r - 3, y + actual_r - 3,
                outline='#ffffff', width=1, tags='circle'
            )
    
    def draw_connections(self, positions):
        """Draw network lines between nearby circles"""
        n = len(positions)
        for i in range(n):
            x1, y1 = positions[i]
            # Connect to every 2nd circle for performance
            for j in range(i + 2, n, 2):
                x2, y2 = positions[j]
                dx = x2 - x1
                dy = y2 - y1
                dist = math.sqrt(dx*dx + dy*dy)
                if dist < 130:
                    alpha = int(35 * (1 - dist / 130))
                    alpha = min(255, max(0, alpha))
                    color = f'#{alpha:02x}{80+alpha:02x}{180+alpha:02x}'
                    self.canvas.create_line(
                        x1, y1, x2, y2,
                        fill=color, width=1, tags='line'
                    )
    
    def draw_particles(self, circles, positions):
        """Draw orbiting particles around each circle"""
        for i, (circle, (x, y)) in enumerate(zip(circles, positions)):
            # 3 particles per circle
            for p in range(3):
                angle = self.time * (circle.speed_x + circle.speed_y) * 1.8 + i * 2 + p * 2.094
                rad_off = circle.radius * 0.85
                px = x + math.cos(angle) * rad_off
                py = y + math.sin(angle * 0.9) * rad_off
                
                size = 2 + int(abs(math.sin(self.time * 4 + i)) * 1.5)
                size = max(1, min(5, size))
                color = f'#{circle.r:02x}{circle.g:02x}{circle.b:02x}'
                self.canvas.create_oval(
                    px - size, py - size, px + size, py + size,
                    fill=color, outline='', tags='particle'
                )
    
    def draw_info(self):
        """Draw overlay text information"""
        # Tuple signature
        self.canvas.create_text(
            12, self.height - 12,
            text="TUPLE_DRIVEN | Data-driven circle system",
            anchor='sw', fill='#4a7a9f', font=('Consolas', 8), tags='info'
        )
        
        # Circle count
        self.canvas.create_text(
            self.width - 12, self.height - 12,
            text=f"Active tuples: {len(self.circles)}",
            anchor='se', fill='#4a7a9f', font=('Consolas', 8), tags='info'
        )
        
        # Title in top-left
        self.canvas.create_text(
            12, 18,
            text="GRAPHICS CARD VISUALIZER",
            anchor='nw', fill='#3a7ca5', font=('Consolas', 10, 'bold'), tags='info'
        )
    
    def animate(self):
        """Main animation loop"""
        try:
            # Calculate delta time
            now = datetime.now()
            dt = (now - self.last_time).total_seconds()
            self.last_time = now
            
            # Update animation time (cap for stability)
            if dt < 0.1:  # Avoid large jumps
                self.time += dt
            
            # Clear dynamic elements
            self.canvas.delete('circle')
            self.canvas.delete('line')
            self.canvas.delete('particle')
            self.canvas.delete('info')
            
            # Draw background if needed
            if not self.background_drawn:
                self.draw_background()
            
            # Get all circle positions
            positions = []
            for circle in self.circles:
                x, y = circle.get_position(self.time, self.width, self.height)
                positions.append((x, y))
            
            # Draw connections (behind circles)
            self.draw_connections(positions)
            
            # Draw all circles
            for circle, (x, y) in zip(self.circles, positions):
                r, g, b = circle.get_color(self.time)
                pulse = circle.get_pulse(self.time)
                self.draw_circle(x, y, circle.radius, r, g, b, pulse)
            
            # Draw particles
            self.draw_particles(self.circles, positions)
            
            # Draw info text
            self.draw_info()
            
            # Update UI
            self.update_ui()
            
        except Exception as e:
            print(f"Animation error: {e}")
        
        # Schedule next frame
        self.root.after(16, self.animate)
    
    def update_ui(self):
        """Update FPS counter and time display"""
        self.frame_count += 1
        
        # Update FPS every second
        now = datetime.now()
        time_diff = (now - self.fps_update_time).total_seconds()
        
        if time_diff >= 1.0:
            self.current_fps = self.frame_count
            self.fps_label.config(text=f"FPS: {self.current_fps}")
            self.frame_count = 0
            self.fps_update_time = now
        
        # Update time display
        self.time_label.config(text=f"time: {self.time:.2f}s")
        
        # Update window title
        self.root.title(f"TUPLE CIRCLE GPU | FPS: {self.current_fps} | Circles: {len(self.circles)}")
    
    def on_resize(self, event):
        """Handle canvas resize"""
        if event.widget == self.canvas:
            self.width = event.width
            self.height = event.height
            self.background_drawn = False
            self.draw_background()
    
    def on_closing(self):
        """Clean shutdown"""
        self.root.destroy()
    
    def run(self):
        """Start the application"""
        self.root.mainloop()


# ============================================
# MAIN ENTRY POINT
# ============================================

if __name__ == "__main__":
    print("=" * 65)
    print("TUPLE CIRCLE GPU ANIMATION - Tkinter Edition")
    print("=" * 65)
    
    total_circles = len(CIRCLE_TUPLES) + len(EXTRA_TUPLES)
    print(f"Total circles loaded: {total_circles}")
    print(f"  • Base tuples: {len(CIRCLE_TUPLES)}")
    print(f"  • Extra tuples: {len(EXTRA_TUPLES)}")
    print()
    print("Animation Features:")
    print("  - Tuple-driven properties (color, position, size, speed)")
    print("  - Organic sinusoidal motion patterns")
    print("  - Dynamic color breathing effects")
    print("  - Glowing circles with gradients")
    print("  - Particle systems around each circle")
    print("  - Network connection lines")
    print("  - Real-time FPS counter")
    print("  - Resizable window")
    print()
    print("=" * 65)
    print("LAUNCHING GRAPHICS CARD SIMULATION...")
    print("Close the window to exit")
    print("=" * 65)
    print()
    
    # Create and run the application
    try:
        app = GPUGraphicsCard()
        app.run()
    except Exception as e:
        print(f"Error: {e}")
        input("Press Enter to exit...")