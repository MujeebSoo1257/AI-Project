import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import json
from datetime import datetime

# ==========================================
# AI CV CHATBOT BUILDER & JOB FINDER
# ==========================================

class CVChatbotApp:

    def __init__(self, root):

        self.root = root
        self.root.title("🤖 AI CV Chatbot & Job Finder")
        self.root.geometry("1100x750")
        self.root.configure(bg="#f0f4f8")

        self.cv_data = {}

        # =========================
        # TITLE
        # =========================
        title = tk.Label(
            root,
            text="🤖 AI CV Chatbot Builder",
            font=("Arial", 24, "bold"),
            bg="#f0f4f8",
            fg="#2c3e50"
        )
        title.pack(pady=10)

        # =========================
        # NOTEBOOK
        # =========================
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        self.cv_tab = tk.Frame(self.notebook, bg="white")
        self.preview_tab = tk.Frame(self.notebook, bg="white")
        self.jobs_tab = tk.Frame(self.notebook, bg="white")

        self.notebook.add(self.cv_tab, text="📝 Create CV")
        self.notebook.add(self.preview_tab, text="👁 Preview CV")
        self.notebook.add(self.jobs_tab, text="💼 Find Jobs")

        self.create_cv_tab()
        self.create_preview_tab()
        self.create_jobs_tab()

    # ==========================================
    # CREATE CV TAB
    # ==========================================
    def create_cv_tab(self):

        canvas = tk.Canvas(self.cv_tab, bg="white")
        scrollbar = ttk.Scrollbar(
            self.cv_tab,
            orient="vertical",
            command=canvas.yview
        )

        scrollable_frame = tk.Frame(canvas, bg="white")

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        labels = [
            "Full Name",
            "Email",
            "Phone",
            "Address",
            "Nationality",
            "Languages",
            "Skills",
            "Education",
            "Experience",
            "Achievements",
            "Hobbies",
            "References"
        ]

        self.entries = {}

        for i, label in enumerate(labels):

            tk.Label(
                scrollable_frame,
                text=label + ":",
                font=("Arial", 12, "bold"),
                bg="white"
            ).grid(row=i, column=0, padx=10, pady=10, sticky="nw")

            # MULTILINE TEXT BOXES
            if label in [
                "Skills",
                "Education",
                "Experience",
                "Achievements",
                "Hobbies",
                "References"
            ]:

                text = tk.Text(
                    scrollable_frame,
                    width=60,
                    height=4,
                    font=("Arial", 10)
                )

                text.grid(row=i, column=1, padx=10, pady=10)

                self.entries[label] = text

            else:

                entry = tk.Entry(
                    scrollable_frame,
                    width=65,
                    font=("Arial", 11)
                )

                entry.grid(row=i, column=1, padx=10, pady=10)

                self.entries[label] = entry

        # ==========================================
        # BUTTONS
        # ==========================================

        btn_frame = tk.Frame(scrollable_frame, bg="white")
        btn_frame.grid(row=len(labels) + 1, column=0, columnspan=2, pady=30)

        tk.Button(
            btn_frame,
            text="💾 Save CV",
            command=self.save_cv,
            bg="#2ecc71",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            btn_frame,
            text="👁 Preview CV",
            command=self.preview_cv,
            bg="#3498db",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        ).grid(row=0, column=1, padx=10)

        tk.Button(
            btn_frame,
            text="📄 Export CV",
            command=self.export_cv,
            bg="#f39c12",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        ).grid(row=0, column=2, padx=10)

        tk.Button(
            btn_frame,
            text="🗑 Clear",
            command=self.clear_fields,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        ).grid(row=0, column=3, padx=10)

    # ==========================================
    # PREVIEW TAB
    # ==========================================
    def create_preview_tab(self):

        self.preview_text = tk.Text(
            self.preview_tab,
            font=("Courier New", 11),
            wrap="word",
            bg="white"
        )

        self.preview_text.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    # ==========================================
    # JOB TAB
    # ==========================================
    def create_jobs_tab(self):

        tk.Label(
            self.jobs_tab,
            text="💼 Recommended Jobs",
            font=("Arial", 18, "bold"),
            bg="white",
            fg="#2c3e50"
        ).pack(pady=15)

        self.jobs_listbox = tk.Listbox(
            self.jobs_tab,
            width=100,
            height=20,
            font=("Arial", 11)
        )

        self.jobs_listbox.pack(padx=20, pady=20)

        tk.Button(
            self.jobs_tab,
            text="🔍 Find Jobs",
            command=self.find_jobs,
            bg="#9b59b6",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=25,
            pady=10
        ).pack(pady=10)

    # ==========================================
    # GET ALL DATA
    # ==========================================
    def collect_data(self):

        self.cv_data = {}

        for key, widget in self.entries.items():

            if isinstance(widget, tk.Text):
                value = widget.get("1.0", tk.END).strip()
            else:
                value = widget.get().strip()

            self.cv_data[key] = value

    # ==========================================
    # SAVE CV
    # ==========================================
    def save_cv(self):

        self.collect_data()

        if not self.cv_data["Full Name"]:
            messagebox.showerror("Error", "Full Name Required")
            return

        filename = f"{self.cv_data['Full Name'].replace(' ', '_')}_CV.json"

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(self.cv_data, file, indent=4)

        messagebox.showinfo("Success", "✅ CV Saved Successfully!")

    # ==========================================
    # PREVIEW CV
    # ==========================================
    def preview_cv(self):

        self.collect_data()

        self.preview_text.delete("1.0", tk.END)

        cv_preview = f"""
============================================================
                    PROFESSIONAL CV
============================================================

👤 FULL NAME
{self.cv_data.get('Full Name', '')}

📧 EMAIL
{self.cv_data.get('Email', '')}

📱 PHONE
{self.cv_data.get('Phone', '')}

🏠 ADDRESS
{self.cv_data.get('Address', '')}

🌍 NATIONALITY
{self.cv_data.get('Nationality', '')}

🗣 LANGUAGES
{self.cv_data.get('Languages', '')}

============================================================
💡 SKILLS
============================================================
{self.cv_data.get('Skills', '')}

============================================================
🎓 EDUCATION
============================================================
{self.cv_data.get('Education', '')}

============================================================
💼 EXPERIENCE
============================================================
{self.cv_data.get('Experience', '')}

============================================================
🏆 ACHIEVEMENTS
============================================================
{self.cv_data.get('Achievements', '')}

============================================================
🎯 HOBBIES
============================================================
{self.cv_data.get('Hobbies', '')}

============================================================
📞 REFERENCES
============================================================
{self.cv_data.get('References', '')}

============================================================
📅 GENERATED DATE
{datetime.now().strftime('%Y-%m-%d')}
============================================================
"""

        self.preview_text.insert(tk.END, cv_preview)

        self.notebook.select(self.preview_tab)

    # ==========================================
    # EXPORT CV
    # ==========================================
    def export_cv(self):

        content = self.preview_text.get("1.0", tk.END)

        if not content.strip():
            self.preview_cv()
            content = self.preview_text.get("1.0", tk.END)

        filename = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if filename:

            with open(filename, "w", encoding="utf-8") as file:
                file.write(content)

            messagebox.showinfo(
                "Success",
                "✅ CV Exported Successfully!"
            )

    # ==========================================
    # FIND JOBS
    # ==========================================
    def find_jobs(self):

        self.jobs_listbox.delete(0, tk.END)

        skills = ""

        skill_widget = self.entries["Skills"]

        if isinstance(skill_widget, tk.Text):
            skills = skill_widget.get("1.0", tk.END).lower()

        jobs = []

        if "python" in skills:
            jobs.extend([
                "Python Developer - Remote",
                "Backend Developer - Karachi",
                "AI Python Engineer - Lahore"
            ])

        if "web" in skills or "html" in skills:
            jobs.extend([
                "Frontend Developer - Islamabad",
                "Full Stack Developer - Remote"
            ])

        if "ai" in skills or "machine learning" in skills:
            jobs.extend([
                "Machine Learning Engineer",
                "AI Research Assistant",
                "Data Scientist"
            ])

        if "java" in skills:
            jobs.extend([
                "Java Developer",
                "Software Engineer"
            ])

        if "graphic" in skills:
            jobs.extend([
                "Graphic Designer",
                "UI/UX Designer"
            ])

        if not jobs:
            jobs.extend([
                "Computer Operator",
                "Office Assistant",
                "IT Support Engineer"
            ])

        for job in jobs:
            self.jobs_listbox.insert(tk.END, "✅ " + job)

        messagebox.showinfo(
            "Jobs",
            "✅ Recommended Jobs Loaded!"
        )

    # ==========================================
    # CLEAR ALL FIELDS
    # ==========================================
    def clear_fields(self):

        for widget in self.entries.values():

            if isinstance(widget, tk.Text):
                widget.delete("1.0", tk.END)

            else:
                widget.delete(0, tk.END)

        self.preview_text.delete("1.0", tk.END)

        self.jobs_listbox.delete(0, tk.END)

        messagebox.showinfo(
            "Cleared",
            "✅ All Fields Cleared!"
        )

# ==========================================
# MAIN
# ==========================================

def main():

    root = tk.Tk()

    app = CVChatbotApp(root)

    root.mainloop()

if __name__ == "__main__":
    main()
