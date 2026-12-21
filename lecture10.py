import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

class WorkshopApp:

    def __init__(self, root):
        self.root = root
        self.root.title("AI Workshop Management System")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f0f0")

        self.file = "workshops.json"

        self.workshops = []

        self.load_data()

        title = tk.Label(
            root,
            text="AI Workshop Management System",
            font=("Arial", 22, "bold"),
            bg="#f0f0f0",
            fg="blue"
        )
        title.pack(pady=10)

        form_frame = tk.Frame(root, bg="#f0f0f0")
        form_frame.pack(pady=10)

        tk.Label(form_frame, text="Workshop Title:", bg="#f0f0f0").grid(row=0, column=0, padx=10, pady=10)

        self.title_entry = tk.Entry(form_frame, width=40)
        self.title_entry.grid(row=0, column=1)

        tk.Label(form_frame, text="Instructor:", bg="#f0f0f0").grid(row=1, column=0, padx=10, pady=10)

        self.instructor_entry = tk.Entry(form_frame, width=40)
        self.instructor_entry.grid(row=1, column=1)

        tk.Label(form_frame, text="Duration:", bg="#f0f0f0").grid(row=2, column=0, padx=10, pady=10)

        self.duration_entry = tk.Entry(form_frame, width=40)
        self.duration_entry.grid(row=2, column=1)

        tk.Label(form_frame, text="Fee:", bg="#f0f0f0").grid(row=3, column=0, padx=10, pady=10)

        self.fee_entry = tk.Entry(form_frame, width=40)
        self.fee_entry.grid(row=3, column=1)

        button_frame = tk.Frame(root, bg="#f0f0f0")
        button_frame.pack(pady=10)

        add_btn = tk.Button(
            button_frame,
            text="Add Workshop",
            bg="green",
            fg="white",
            width=15,
            command=self.add_workshop
        )
        add_btn.grid(row=0, column=0, padx=10)

        delete_btn = tk.Button(
            button_frame,
            text="Delete Workshop",
            bg="red",
            fg="white",
            width=15,
            command=self.delete_workshop
        )
        delete_btn.grid(row=0, column=1, padx=10)

        refresh_btn = tk.Button(
            button_frame,
            text="Refresh",
            bg="blue",
            fg="white",
            width=15,
            command=self.show_workshops
        )
        refresh_btn.grid(row=0, column=2, padx=10)

        columns = ("Title", "Instructor", "Duration", "Fee")

        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=15)

        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=200)

        self.tree.pack(pady=20)

        self.show_workshops()

    def load_data(self):

        if os.path.exists(self.file):
            with open(self.file, "r") as f:
                self.workshops = json.load(f)

    def save_data(self):

        with open(self.file, "w") as f:
            json.dump(self.workshops, f, indent=4)

    def add_workshop(self):

        title = self.title_entry.get()
        instructor = self.instructor_entry.get()
        duration = self.duration_entry.get()
        fee = self.fee_entry.get()

        if title == "" or instructor == "":
            messagebox.showerror("Error", "Please fill all fields")
            return

        workshop = {
            "title": title,
            "instructor": instructor,
            "duration": duration,
            "fee": fee
        }

        self.workshops.append(workshop)

        self.save_data()

        self.show_workshops()

        self.title_entry.delete(0, tk.END)
        self.instructor_entry.delete(0, tk.END)
        self.duration_entry.delete(0, tk.END)
        self.fee_entry.delete(0, tk.END)

        messagebox.showinfo("Success", "Workshop Added Successfully")

    def show_workshops(self):

        for item in self.tree.get_children():
            self.tree.delete(item)

        for workshop in self.workshops:
            self.tree.insert(
                "",
                tk.END,
                values=(
                    workshop["title"],
                    workshop["instructor"],
                    workshop["duration"],
                    workshop["fee"]
                )
            )

    def delete_workshop(self):

        selected = self.tree.selection()

        if not selected:
            messagebox.showwarning("Warning", "Select a workshop")
            return

        item = self.tree.item(selected[0])

        title = item["values"][0]

        self.workshops = [
            w for w in self.workshops
            if w["title"] != title
        ]

        self.save_data()

        self.show_workshops()

        messagebox.showinfo("Deleted", "Workshop Deleted")


root = tk.Tk()

app = WorkshopApp(root)

root.mainloop()
