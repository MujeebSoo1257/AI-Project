
import tkinter as tk

root = tk.Tk()
root.title("Network Simulator")
root.geometry("900x600")

canvas = tk.Canvas(root, bg="white")
canvas.pack(fill="both", expand=True)

# Devices
router = (450, 100)
switch = (450, 250)
pc1 = (200, 450)
pc2 = (450, 450)
pc3 = (700, 450)

# Draw Router
canvas.create_oval(router[0]-30, router[1]-30,
                   router[0]+30, router[1]+30,
                   fill="red")
canvas.create_text(router[0], router[1], text="Router", fill="white")

# Draw Switch
canvas.create_rectangle(switch[0]-35, switch[1]-25,
                        switch[0]+35, switch[1]+25,
                        fill="blue")
canvas.create_text(switch[0], switch[1], text="Switch", fill="white")

# Draw PCs
for x, y, name in [
    (pc1[0], pc1[1], "PC-1"),
    (pc2[0], pc2[1], "PC-2"),
    (pc3[0], pc3[1], "PC-3")
]:
    canvas.create_rectangle(x-40, y-30, x+40, y+30, fill="green")
    canvas.create_text(x, y, text=name, fill="white")

# Connections
canvas.create_line(router[0], router[1]+30, switch[0], switch[1]-25, width=3)
canvas.create_line(switch[0], switch[1]+25, pc1[0], pc1[1]-30, width=3)
canvas.create_line(switch[0], switch[1]+25, pc2[0], pc2[1]-30, width=3)
canvas.create_line(switch[0], switch[1]+25, pc3[0], pc3[1]-30, width=3)

# Packet Animation
packet = canvas.create_oval(router[0]-5, router[1]-5,
                            router[0]+5, router[1]+5,
                            fill="yellow")

path = [
    (450, 100),
    (450, 250),
    (450, 450)
]

step = 0

def animate():
    global step

    if step < len(path) - 1:
        x1, y1 = path[step]
        x2, y2 = path[step + 1]

        move_packet(x1, y1, x2, y2)
        step += 1
    else:
        step = 0
        canvas.coords(packet, 445, 95, 455, 105)

    root.after(1500, animate)

def move_packet(x1, y1, x2, y2):
    steps = 50

    def run(i=0):
        if i <= steps:
            x = x1 + (x2 - x1) * i / steps
            y = y1 + (y2 - y1) * i / steps
            canvas.coords(packet, x-5, y-5, x+5, y+5)
            root.after(20, lambda: run(i+1))

    run()

btn = tk.Button(root, text="Send Packet", command=animate,
                font=("Arial", 12, "bold"))
btn.pack(pady=10)

root.mainloop()