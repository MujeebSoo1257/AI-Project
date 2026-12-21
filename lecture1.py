import tkinter as tk
from tkinter import messagebox
from datetime import datetime
import random

# =========================
# WINDOW
# =========================
root = tk.Tk()
root.title("Foodpanda Style App + AI Chatbot")
root.geometry("650x850")
root.configure(bg="#ff2b85")

# =========================
# MENU DATA
# =========================
menu = {
    "Burger": 250,
    "Pizza": 500,
    "Fries": 150,
    "Biryani": 300,
    "Cold Drink": 100,
    "Zinger Burger": 400,
    "Sandwich": 200,
    "Pasta": 450,
    "BBQ": 700
}

cart = {}

# =========================
# FUNCTIONS
# =========================
def add_item(item):
    if item in cart:
        cart[item] += 1
    else:
        cart[item] = 1

    update_cart()

def update_cart():
    listbox.delete(0, tk.END)

    total = 0

    for item, qty in cart.items():
        price = menu[item] * qty
        total += price

        listbox.insert(
            tk.END,
            f"{item} x {qty} = Rs {price}"
        )

    total_label.config(text=f"Total Bill: Rs {total}")

def clear_cart():
    cart.clear()
    update_cart()

def verify_data():

    if name_entry.get() == "":
        messagebox.showerror("Error", "Enter customer name")
        return False

    if phone_entry.get() == "":
        messagebox.showerror("Error", "Enter phone number")
        return False

    if not phone_entry.get().isdigit():
        messagebox.showerror("Error", "Phone must be numbers")
        return False

    if len(phone_entry.get()) < 11:
        messagebox.showerror("Error", "Phone number invalid")
        return False

    address = address_text.get("1.0", tk.END).strip()

    if address == "":
        messagebox.showerror("Error", "Enter delivery address")
        return False

    return True

def online_payment():

    method = payment_var.get()

    if method == "JazzCash":
        return "JazzCash Payment Successful"

    elif method == "EasyPaisa":
        return "EasyPaisa Payment Successful"

    elif method == "Credit/Debit Card":
        return "Card Payment Successful"

    else:
        return "Cash on Delivery"

def checkout():

    if not cart:
        messagebox.showwarning(
            "Cart Empty",
            "Please add food items first!"
        )
        return

    if not verify_data():
        return

    total = 0

    for item, qty in cart.items():
        total += menu[item] * qty

    order_id = random.randint(1000, 9999)

    payment_status = online_payment()

    current_time = datetime.now().strftime(
        "%d-%m-%Y %I:%M:%S %p"
    )

    receipt = f"""
========================
      FOOD RECEIPT
========================

Order ID: {order_id}

Customer Name:
{name_entry.get()}

Phone:
{phone_entry.get()}

Address:
{address_text.get("1.0", tk.END)}

Payment Method:
{payment_var.get()}

Payment Status:
{payment_status}

Order Time:
{current_time}

========================
ORDER DETAILS
========================
"""

    for item, qty in cart.items():
        price = menu[item] * qty

        receipt += f"\n{item} x {qty} = Rs {price}"

    receipt += f"""

========================
TOTAL BILL = Rs {total}
========================

Your order is confirmed 🚀
"""

    messagebox.showinfo(
        "Order Confirmed",
        receipt
    )

    save_order(receipt)

    clear_cart()

def save_order(receipt):

    with open("orders.txt", "a", encoding="utf-8") as file:
        file.write(receipt)
        file.write("\n\n")

# =========================
# SIMPLE AI CHATBOT
# =========================
def chatbot_reply():

    user_msg = chatbot_entry.get().lower()

    if user_msg == "":
        return

    chat_area.insert(tk.END, f"\nYou: {user_msg}\n")

    if "hello" in user_msg:
        bot = "Hello 👋 Welcome to Food App"

    elif "menu" in user_msg:
        bot = "We have Burger, Pizza, Biryani, Pasta, BBQ"

    elif "price" in user_msg:
        bot = "Burger Rs250, Pizza Rs500, Fries Rs150"

    elif "payment" in user_msg:
        bot = "We support JazzCash, EasyPaisa, Card & Cash"

    elif "bye" in user_msg:
        bot = "Thank you ❤️"

    else:
        bot = "I am Food AI Bot 🤖"

    chat_area.insert(tk.END, f"Bot: {bot}\n")

    chatbot_entry.delete(0, tk.END)

# =========================
# TITLE
# =========================
title = tk.Label(
    root,
    text="🍔 Foodpanda Style Food App",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 22, "bold")
)

title.pack(pady=10)

# =========================
# CUSTOMER DETAILS
# =========================
details_frame = tk.Frame(root, bg="#ff2b85")
details_frame.pack()

tk.Label(
    details_frame,
    text="Customer Name",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 12, "bold")
).pack()

name_entry = tk.Entry(
    details_frame,
    width=40,
    font=("Arial", 11)
)

name_entry.pack(pady=5)

tk.Label(
    details_frame,
    text="Phone Number",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 12, "bold")
).pack()

phone_entry = tk.Entry(
    details_frame,
    width=40,
    font=("Arial", 11)
)

phone_entry.pack(pady=5)

tk.Label(
    details_frame,
    text="Delivery Address",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 12, "bold")
).pack()

address_text = tk.Text(
    details_frame,
    width=40,
    height=3,
    font=("Arial", 11)
)

address_text.pack(pady=5)

# =========================
# MENU
# =========================
menu_frame = tk.Frame(root, bg="#ff2b85")
menu_frame.pack(pady=10)

tk.Label(
    menu_frame,
    text="🍟 FOOD MENU",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 18, "bold")
).pack()

for item, price in menu.items():

    tk.Button(
        menu_frame,
        text=f"{item} - Rs {price}",
        width=30,
        bg="white",
        fg="black",
        font=("Arial", 11, "bold"),
        command=lambda i=item: add_item(i)
    ).pack(pady=3)

# =========================
# CART
# =========================
tk.Label(
    root,
    text="🛒 CART",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 18, "bold")
).pack()

listbox = tk.Listbox(
    root,
    width=50,
    height=8,
    font=("Arial", 11)
)

listbox.pack()

# =========================
# TOTAL LABEL
# =========================
total_label = tk.Label(
    root,
    text="Total Bill: Rs 0",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 16, "bold")
)

total_label.pack(pady=10)

# =========================
# PAYMENT OPTIONS
# =========================
payment_frame = tk.Frame(root, bg="#ff2b85")
payment_frame.pack()

tk.Label(
    payment_frame,
    text="💳 Select Payment Method",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 14, "bold")
).pack()

payment_var = tk.StringVar()
payment_var.set("Cash on Delivery")

payments = [
    "Cash on Delivery",
    "JazzCash",
    "EasyPaisa",
    "Credit/Debit Card"
]

for method in payments:

    tk.Radiobutton(
        payment_frame,
        text=method,
        variable=payment_var,
        value=method,
        bg="#ff2b85",
        fg="white",
        selectcolor="black",
        font=("Arial", 11, "bold")
    ).pack(anchor="w")

# =========================
# BUTTONS
# =========================
btn_frame = tk.Frame(root, bg="#ff2b85")
btn_frame.pack(pady=10)

tk.Button(
    btn_frame,
    text="Clear Cart",
    bg="black",
    fg="white",
    width=15,
    font=("Arial", 11, "bold"),
    command=clear_cart
).grid(row=0, column=0, padx=10)

tk.Button(
    btn_frame,
    text="Checkout",
    bg="green",
    fg="white",
    width=15,
    font=("Arial", 11, "bold"),
    command=checkout
).grid(row=0, column=1, padx=10)

# =========================
# AI CHATBOT
# =========================
chatbot_frame = tk.Frame(root, bg="#ff2b85")
chatbot_frame.pack(pady=15)

tk.Label(
    chatbot_frame,
    text="🤖 Food AI Chatbot",
    bg="#ff2b85",
    fg="white",
    font=("Arial", 16, "bold")
).pack()

chat_area = tk.Text(
    chatbot_frame,
    width=55,
    height=8,
    font=("Arial", 10)
)

chat_area.pack(pady=5)

chatbot_entry = tk.Entry(
    chatbot_frame,
    width=40,
    font=("Arial", 11)
)

chatbot_entry.pack(side=tk.LEFT, padx=5)

tk.Button(
    chatbot_frame,
    text="Send",
    bg="blue",
    fg="white",
    font=("Arial", 10, "bold"),
    command=chatbot_reply
).pack(side=tk.LEFT)

# =========================
# RUN APP
# =========================
root.mainloop()
