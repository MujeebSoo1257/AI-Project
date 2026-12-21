
import tkinter as tk
from tkinter import messagebox, simpledialog
from datetime import datetime
import random

# ================= WINDOW =================
root = tk.Tk()
root.title("General Store AI App 🏪")
root.geometry("650x850")
root.configure(bg="#1f1f1f")

# ================= PRODUCTS =================
products = {
    "Rice 1kg 🍚": 200,
    "Sugar 1kg 🍬": 180,
    "Flour 1kg 🌾": 150,
    "Milk 🥛": 120,
    "Eggs 🥚": 300,
    "Tea Pack 🍵": 250,
    "Oil 1L 🛢️": 500,
    "Soap 🧼": 80,
    "Shampoo 🧴": 220,
    "Bread 🍞": 100,
    "Biscuits 🍪": 90
}

cart = {}

# ================= AI SUGGESTION =================
def ai_suggest(item):
    item = item.lower()

    if "rice" in item:
        return "AI Suggestion: Add Oil 🛢️ for better cooking"
    elif "milk" in item:
        return "AI Suggestion: Add Tea 🍵 or Sugar 🍬"
    elif "soap" in item:
        return "AI Suggestion: Add Shampoo 🧴"
    elif "egg" in item:
        return "AI Suggestion: Add Bread 🍞 or Milk 🥛"
    else:
        return "AI Suggestion: Popular combo items available!"

# ================= ADD ITEM =================
def add_item(item):
    if item in cart:
        cart[item] += 1
    else:
        cart[item] = 1

    suggestion_label.config(text=ai_suggest(item))
    update_cart()

# ================= REMOVE ITEM =================
def remove_item():
    try:
        selected = listbox.get(listbox.curselection())
        item_name = selected.split(" x ")[0]

        if cart[item_name] > 1:
            cart[item_name] -= 1
        else:
            del cart[item_name]

        update_cart()

    except:
        messagebox.showwarning("Warning", "Select item first!")

# ================= UPDATE CART =================
def update_cart():
    listbox.delete(0, tk.END)
    total = 0

    for item, qty in cart.items():
        price = products[item] * qty
        total += price
        listbox.insert(tk.END, f"{item} x {qty} = Rs {price}")

    total_label.config(text=f"Total: Rs {total}")

# ================= CLEAR CART =================
def clear_cart():
    cart.clear()
    update_cart()
    suggestion_label.config(text="AI Suggestion: Start shopping 🏪")

# ================= GENERATE BILL =================
def generate_bill(payment_method):
    bill_text.delete("1.0", tk.END)

    bill_no = random.randint(1000, 9999)
    time_now = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    bill_text.insert(tk.END, "========= GENERAL STORE =========\n")
    bill_text.insert(tk.END, f"Bill No: {bill_no}\n")
    bill_text.insert(tk.END, f"Date: {time_now}\n")
    bill_text.insert(tk.END, "=================================\n\n")

    total = 0

    for item, qty in cart.items():
        price = products[item] * qty
        total += price

        bill_text.insert(
            tk.END,
            f"{item}\nQty: {qty}   Price: Rs {price}\n\n"
        )

    tax = total * 0.05
    final_total = total + tax

    bill_text.insert(tk.END, "---------------------------------\n")
    bill_text.insert(tk.END, f"Subtotal: Rs {total}\n")
    bill_text.insert(tk.END, f"Tax (5%): Rs {tax:.2f}\n")
    bill_text.insert(tk.END, f"Final Total: Rs {final_total:.2f}\n")
    bill_text.insert(tk.END, f"Payment Method: {payment_method}\n")
    bill_text.insert(tk.END, "=================================\n")
    bill_text.insert(tk.END, "Thank You For Shopping 🏪\n")

# ================= CASH PAYMENT =================
def cash_payment():
    if not cart:
        messagebox.showwarning("Empty Cart", "Please add items first!")
        return

    generate_bill("Cash")
    messagebox.showinfo("Payment Success", "Cash Payment Successful ✅")

# ================= ONLINE PAYMENT =================
def online_payment():
    if not cart:
        messagebox.showwarning("Empty Cart", "Please add items first!")
        return

    acc = simpledialog.askstring(
        "Online Payment",
        "Enter Account Number:"
    )

    if not acc:
        return

    otp = random.randint(1000, 9999)

    user_otp = simpledialog.askinteger(
        "Verification OTP",
        f"Your OTP is: {otp}\nEnter OTP:"
    )

    if user_otp == otp:
        generate_bill("Online Payment")
        messagebox.showinfo(
            "Payment Success",
            "Online Payment Verified Successfully ✅"
        )
    else:
        messagebox.showerror(
            "Failed",
            "Wrong OTP! Payment Failed ❌"
        )

# ================= CHECKOUT =================
def checkout():
    if not cart:
        messagebox.showwarning("Empty Cart", "Please add items first!")
    else:
        payment_window = tk.Toplevel(root)
        payment_window.title("Select Payment")
        payment_window.geometry("300x200")
        payment_window.configure(bg="#2b2b2b")

        tk.Label(
            payment_window,
            text="Choose Payment Method",
            bg="#2b2b2b",
            fg="white",
            font=("Arial", 14, "bold")
        ).pack(pady=20)

        tk.Button(
            payment_window,
            text="Cash Payment 💵",
            bg="green",
            fg="white",
            width=20,
            font=("Arial", 11, "bold"),
            command=lambda: [cash_payment(), payment_window.destroy()]
        ).pack(pady=10)

        tk.Button(
            payment_window,
            text="Online Payment 💳",
            bg="blue",
            fg="white",
            width=20,
            font=("Arial", 11, "bold"),
            command=lambda: [online_payment(), payment_window.destroy()]
        ).pack(pady=10)

# ================= TITLE =================
title = tk.Label(
    root,
    text="🏪 General Store AI App",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 22, "bold")
)
title.pack(pady=10)

# ================= PRODUCT FRAME =================
frame = tk.Frame(root, bg="#1f1f1f")
frame.pack()

for item, price in products.items():
    tk.Button(
        frame,
        text=f"{item} - Rs {price}",
        width=40,
        bg="white",
        fg="black",
        font=("Arial", 11),
        command=lambda i=item: add_item(i)
    ).pack(pady=3)

# ================= AI LABEL =================
suggestion_label = tk.Label(
    root,
    text="AI Suggestion: Start shopping 🏪",
    bg="#1f1f1f",
    fg="yellow",
    font=("Arial", 12, "bold")
)
suggestion_label.pack(pady=10)

# ================= CART =================
tk.Label(
    root,
    text="🛒 Shopping Cart",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 18, "bold")
).pack()

listbox = tk.Listbox(
    root,
    width=60,
    height=10,
    font=("Arial", 10)
)
listbox.pack(pady=10)

# ================= TOTAL =================
total_label = tk.Label(
    root,
    text="Total: Rs 0",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 15, "bold")
)
total_label.pack(pady=10)

# ================= BUTTON FRAME =================
btn_frame = tk.Frame(root, bg="#1f1f1f")
btn_frame.pack(pady=10)

tk.Button(
    btn_frame,
    text="Remove Item ❌",
    bg="orange",
    fg="black",
    width=15,
    font=("Arial", 10, "bold"),
    command=remove_item
).grid(row=0, column=0, padx=5)

tk.Button(
    btn_frame,
    text="Clear Cart 🗑️",
    bg="red",
    fg="white",
    width=15,
    font=("Arial", 10, "bold"),
    command=clear_cart
).grid(row=0, column=1, padx=5)

tk.Button(
    btn_frame,
    text="Checkout 💳",
    bg="green",
    fg="white",
    width=15,
    font=("Arial", 10, "bold"),
    command=checkout
).grid(row=0, column=2, padx=5)

# ================= BILL AREA =================
tk.Label(
    root,
    text="🧾 Bill Receipt",
    bg="#1f1f1f",
    fg="white",
    font=("Arial", 18, "bold")
).pack(pady=10)

bill_text = tk.Text(
    root,
    width=70,
    height=15,
    font=("Courier", 10)
)
bill_text.pack(pady=10)

# ================= RUN =================
root.mainloop()
