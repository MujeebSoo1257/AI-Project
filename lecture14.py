# ==========================================================
# iPhone 16 Pro Max VS OPPO A6s Pro
# FULL MOBILE COMPARISON APP WITH IMAGES
# USING PYTHON TKINTER
# ==========================================================

# INSTALL FIRST:
# pip install pillow requests

# ==========================================================
# IMPORTS
# ==========================================================

import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import requests
from io import BytesIO
import webbrowser

# ==========================================================
# WINDOW
# ==========================================================

root = tk.Tk()
root.title("📱 Mobile Comparison App")
root.geometry("1450x850")
root.configure(bg="#101010")

# ==========================================================
# MOBILE DATA
# ==========================================================

iphone = {

    "name": "iPhone 16 Pro Max",

    "price": "Rs 550,000",

    "display": "6.9 OLED 120Hz",

    "processor": "Apple A18 Pro Chip",

    "camera": "48MP + 5X Zoom Camera",

    "battery": "4700mAh",

    "gaming": "Ultra Smooth Gaming",

    "quality": "Premium Titanium Body",

    "security": "Face ID",

    "os": "iOS 18",

    "storage": "256GB / 512GB / 1TB",

    "ram": "8GB",

    "website": "https://www.apple.com/iphone/",

    "image":
    "https://images.unsplash.com/photo-1695048133142-1a20484d2569"

}

# ==========================================================

oppo = {

    "name": "OPPO A6s Pro",

    "price": "Rs 75,000",

    "display": "6.8 AMOLED 120Hz",

    "processor": "Snapdragon Processor",

    "camera": "50MP AI Camera",

    "battery": "7000mAh",

    "gaming": "Good Gaming Performance",

    "quality": "Mid Range Android Phone",

    "security": "Fingerprint Unlock",

    "os": "Android ColorOS",

    "storage": "128GB / 256GB",

    "ram": "8GB / 12GB",

    "website": "https://www.oppo.com/",

    "image":
    "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9"

}

# ==========================================================
# TITLE
# ==========================================================

title = tk.Label(

    root,

    text="📱 iPhone 16 Pro Max VS OPPO A6s Pro",

    font=("Arial", 28, "bold"),

    fg="cyan",

    bg="#101010"

)

title.pack(pady=15)

# ==========================================================
# MAIN FRAME
# ==========================================================

main_frame = tk.Frame(
    root,
    bg="#101010"
)

main_frame.pack(fill="both", expand=True)

# ==========================================================
# LOAD IMAGE FUNCTION
# ==========================================================

def load_image(url):

    response = requests.get(url)

    image = Image.open(BytesIO(response.content))

    image = image.resize((320, 320))

    return ImageTk.PhotoImage(image)

# ==========================================================
# LOAD IMAGES
# ==========================================================

iphone_img = load_image(iphone["image"])

oppo_img = load_image(oppo["image"])

# ==========================================================
# LEFT FRAME - IPHONE
# ==========================================================

left_frame = tk.Frame(
    main_frame,
    bg="#1e1e1e",
    bd=3,
    relief="ridge"
)

left_frame.pack(
    side="left",
    padx=20,
    pady=20,
    fill="both",
    expand=True
)

# ==========================================================
# RIGHT FRAME - OPPO
# ==========================================================

right_frame = tk.Frame(
    main_frame,
    bg="#1e1e1e",
    bd=3,
    relief="ridge"
)

right_frame.pack(
    side="right",
    padx=20,
    pady=20,
    fill="both",
    expand=True
)

# ==========================================================
# IPHONE TITLE
# ==========================================================

iphone_title = tk.Label(

    left_frame,

    text="📱 iPhone 16 Pro Max",

    font=("Arial", 24, "bold"),

    fg="white",

    bg="#1e1e1e"

)

iphone_title.pack(pady=10)

# ==========================================================
# IPHONE IMAGE
# ==========================================================

iphone_label = tk.Label(
    left_frame,
    image=iphone_img,
    bg="#1e1e1e"
)

iphone_label.pack(pady=10)

# ==========================================================
# IPHONE DETAILS
# ==========================================================

iphone_text = f"""

💰 Price : {iphone['price']}

📺 Display : {iphone['display']}

⚡ Processor : {iphone['processor']}

📷 Camera : {iphone['camera']}

🔋 Battery : {iphone['battery']}

🎮 Gaming : {iphone['gaming']}

⭐ Quality : {iphone['quality']}

🔐 Security : {iphone['security']}

📲 OS : {iphone['os']}

💾 Storage : {iphone['storage']}

🧠 RAM : {iphone['ram']}

"""

iphone_info = tk.Label(

    left_frame,

    text=iphone_text,

    font=("Arial", 13),

    fg="white",

    bg="#1e1e1e",

    justify="left"

)

iphone_info.pack(pady=10)

# ==========================================================
# OPPO TITLE
# ==========================================================

oppo_title = tk.Label(

    right_frame,

    text="📱 OPPO A6s Pro",

    font=("Arial", 24, "bold"),

    fg="white",

    bg="#1e1e1e"

)

oppo_title.pack(pady=10)

# ==========================================================
# OPPO IMAGE
# ==========================================================

oppo_label = tk.Label(
    right_frame,
    image=oppo_img,
    bg="#1e1e1e"
)

oppo_label.pack(pady=10)

# ==========================================================
# OPPO DETAILS
# ==========================================================

oppo_text = f"""

💰 Price : {oppo['price']}

📺 Display : {oppo['display']}

⚡ Processor : {oppo['processor']}

📷 Camera : {oppo['camera']}

🔋 Battery : {oppo['battery']}

🎮 Gaming : {oppo['gaming']}

⭐ Quality : {oppo['quality']}

🔐 Security : {oppo['security']}

📲 OS : {oppo['os']}

💾 Storage : {oppo['storage']}

🧠 RAM : {oppo['ram']}

"""

oppo_info = tk.Label(

    right_frame,

    text=oppo_text,

    font=("Arial", 13),

    fg="white",

    bg="#1e1e1e",

    justify="left"

)

oppo_info.pack(pady=10)

# ==========================================================
# COMPARE FUNCTION
# ==========================================================

def compare():

    result = """

📱 FINAL COMPARISON

====================================

✅ iPhone 16 Pro Max

• Better Camera
• Better Gaming
• Better Processor
• Better Video Recording
• Better Security
• Premium Build Quality

====================================

✅ OPPO A6s Pro

• 7000mAh Large Battery
• Budget Friendly
• Android Features
• Good Daily Usage

====================================

🏆 WINNER FOR PERFORMANCE:
iPhone 16 Pro Max

🏆 WINNER FOR BATTERY:
OPPO A6s Pro

"""

    messagebox.showinfo(
        "Comparison Result",
        result
    )

# ==========================================================
# WEBSITE FUNCTIONS
# ==========================================================

def open_iphone():

    webbrowser.open(iphone["website"])

# ==========================================================

def open_oppo():

    webbrowser.open(oppo["website"])

# ==========================================================
# BUTTON FRAME
# ==========================================================

button_frame = tk.Frame(
    root,
    bg="#101010"
)

button_frame.pack(pady=20)

# ==========================================================
# BUTTONS
# ==========================================================

compare_btn = tk.Button(

    button_frame,

    text="⚔ Compare",

    font=("Arial", 14, "bold"),

    bg="orange",

    fg="black",

    width=18,

    command=compare
)

compare_btn.grid(row=0, column=0, padx=15)

# ==========================================================

iphone_btn = tk.Button(

    button_frame,

    text="🌐 Apple Website",

    font=("Arial", 14, "bold"),

    bg="blue",

    fg="white",

    width=18,

    command=open_iphone
)

iphone_btn.grid(row=0, column=1, padx=15)

# ==========================================================

oppo_btn = tk.Button(

    button_frame,

    text="🌐 OPPO Website",

    font=("Arial", 14, "bold"),

    bg="green",

    fg="white",

    width=18,

    command=open_oppo
)

oppo_btn.grid(row=0, column=2, padx=15)

# ==========================================================
# FOOTER
# ==========================================================

footer = tk.Label(

    root,

    text="Python Tkinter Mobile Comparison Project 📱",

    font=("Arial", 10),

    fg="gray",

    bg="#101010"

)

footer.pack(side="bottom", pady=10)

# ==========================================================
# RUN APP
# ==========================================================

root.mainloop()