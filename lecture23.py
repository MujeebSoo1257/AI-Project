import tkinter as tk
import math

class WindowsLogo:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Windows Logo")
        self.root.geometry("500x550")
        self.root.configure(bg='#1a1a2e')
        
        # Create canvas
        self.canvas = tk.Canvas(
            self.root,
            width=400,
            height=450,
            bg='#0f0f1a',
            highlightthickness=0
        )
        self.canvas.pack(expand=True)
        
        # Draw Windows logo
        self.draw_windows_logo()
        
    def draw_windows_logo(self):
        """Draw Windows logo with name below"""
        
        # Windows colors
        colors = ['#f25022', '#7fba00', '#00a4ef', '#ffb900']
        
        # Logo position and size
        x, y = 200, 180
        size = 150
        half = size // 2
        
        # Draw 4 quadrants
        quadrants = [
            (x - half, y - half, half, half, 0),  # Top-Left
            (x, y - half, half, half, 1),         # Top-Right
            (x - half, y, half, half, 2),         # Bottom-Left
            (x, y, half, half, 3)                 # Bottom-Right
        ]
        
        for qx, qy, w, h, color_idx in quadrants:
            color = colors[color_idx]
            for i in range(h):
                ratio = i / h
                r = int(color[1:3], 16) * (0.7 + ratio * 0.3)
                g = int(color[3:5], 16) * (0.7 + ratio * 0.3)
                b = int(color[5:7], 16) * (0.7 + ratio * 0.3)
                grad_color = f'#{int(r):02x}{int(g):02x}{int(b):02x}'
                self.canvas.create_line(qx, qy + i, qx + w, qy + i, fill=grad_color)
        
        # White cross lines
        self.canvas.create_line(x, y - half, x, y + half, fill='white', width=3)
        self.canvas.create_line(x - half, y, x + half, y, fill='white', width=3)
        
        # Border
        self.canvas.create_rectangle(
            x - half, y - half, x + half, y + half,
            outline='white', width=2, fill=''
        )
        
        # "11" text in center
        self.canvas.create_text(
            x, y,
            text="11",
            fill='white',
            font=('Segoe UI', 24, 'bold')
        )
        
        # ============================================
        # WINDOWS NAME BELOW THE LOGO
        # ============================================
        
        # Shadow effect for text
        self.canvas.create_text(
            x + 2, y + size//2 + 35,
            text="WINDOWS",
            fill='#000000',
            font=('Segoe UI', 20, 'bold')
        )
        
        # Main Windows text with gradient
        text_colors = ['#f25022', '#7fba00', '#00a4ef', '#ffb900']
        for i, color in enumerate(text_colors):
            self.canvas.create_text(
                x + i, y + size//2 + 33,
                text="WINDOWS",
                fill=color,
                font=('Segoe UI', 20, 'bold')
            )
        
        # White text on top
        self.canvas.create_text(
            x, y + size//2 + 33,
            text="WINDOWS",
            fill='white',
            font=('Segoe UI', 20, 'bold')
        )
        
        # Small subtitle
        self.canvas.create_text(
            x, y + size//2 + 60,
            text="Microsoft Corporation",
            fill='#888888',
            font=('Segoe UI', 9)
        )
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    print("=" * 50)
    print("WINDOWS LOGO WITH NAME")
    print("=" * 50)
    print("\n🚀 Launching...")
    print("=" * 50)
    
    app = WindowsLogo()
    app.run()
