import tkinter as tk
from tkinter import messagebox

# ---------------- WINDOW ----------------
root = tk.Tk()
root.title("Vegetable Shop App")
root.geometry("450x650")
root.configure(bg="green")

# ---------------- DATA ----------------
products = {
    "Potato 🥔": 120,
    "Tomato 🍅": 180,
    "Onion 🧅": 140,
    "Carrot 🥕": 200,
    "Cabbage 🥬": 100,
    "Chili 🌶️": 300
}

cart = {}

# ---------------- FUNCTIONS ----------------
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
        price = products[item] * qty
        total += price
        listbox.insert(tk.END, f"{item} x {qty} = Rs {price}")

    total_label.config(text=f"Total: Rs {total}")

def clear_cart():
    cart.clear()
    update_cart()

def checkout():
    if not cart:
        messagebox.showwarning("Empty Cart", "Please add vegetables first!")
    else:
        messagebox.showinfo("Success", "Order Placed Successfully 🥦🛒")
        clear_cart()

# ---------------- TITLE ----------------
title = tk.Label(root, text="🥦 Vegetable Shop App", bg="green",
                 fg="white", font=("Arial", 20, "bold"))
title.pack(pady=10)

# ---------------- PRODUCTS ----------------
frame = tk.Frame(root, bg="green")
frame.pack()

for item, price in products.items():
    tk.Button(frame,
              text=f"{item} - Rs {price}",
              width=30,
              bg="white",
              fg="black",
              font=("Arial", 12),
              command=lambda i=item: add_item(i)).pack(pady=5)

# ---------------- CART ----------------
tk.Label(root, text="🛒 Cart", bg="green",
         fg="white", font=("Arial", 16, "bold")).pack(pady=10)

listbox = tk.Listbox(root, width=40, height=10)
listbox.pack()

# ---------------- TOTAL ----------------
total_label = tk.Label(root, text="Total: Rs 0",
                       bg="green", fg="white",
                       font=("Arial", 14, "bold"))
total_label.pack(pady=10)

# ---------------- BUTTONS ----------------
btn_frame = tk.Frame(root, bg="green")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Clear Cart",
          command=clear_cart,
          bg="black", fg="white", width=12).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Checkout",
          command=checkout,
          bg="blue", fg="white", width=12).grid(row=0, column=1, padx=5)

# ---------------- RUN ----------------
root.mainloop()