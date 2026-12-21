import tkinter as tk
from tkinter import messagebox, ttk
import firebase_admin
from firebase_admin import credentials, firestore
import os
import re
from datetime import datetime

# ---------------- FIREBASE SETUP ----------------
firebase_connected = False
db = None

# Check if service account file exists
if not os.path.exists("serviceAccountKey.json"):
    messagebox.showwarning("Warning", 
        "serviceAccountKey.json not found!\n\n"
        "Please follow these steps:\n"
        "1. Go to Firebase Console\n"
        "2. Project Settings → Service Accounts\n"
        "3. Generate New Private Key\n"
        "4. Save the file as 'serviceAccountKey.json' in the same folder\n\n"
        "The app will continue in demo mode.")
else:
    try:
        cred = credentials.Certificate("serviceAccountKey.json")
        
        if not firebase_admin._apps:
            firebase_admin.initialize_app(cred)
        
        db = firestore.client()
        firebase_connected = True
        print("✅ Firebase connected successfully!")
    except Exception as e:
        messagebox.showerror("Firebase Error", 
            f"Failed to connect to Firebase:\n{str(e)}\n\n"
            f"Please check your serviceAccountKey.json file.")
        firebase_connected = False

# ---------------- DEMO MODE (If Firebase not connected) ----------------
demo_data = []
demo_counter = 1

def is_firebase_ready():
    """Check if Firebase is ready for operations"""
    if not firebase_connected:
        messagebox.showwarning("Demo Mode", 
            "Firebase is not connected. Using demo mode.\n"
            "Data will not be saved to cloud.\n\n"
            "To connect Firebase, add valid serviceAccountKey.json")
        return False
    return True

# ---------------- SAVE DATA ----------------
def save_data():
    name = entry_name.get().strip()
    email = entry_email.get().strip()

    if name == "" or email == "":
        messagebox.showerror("Error", "Please fill all fields (Name and Email)")
        return
    
    # Email validation
    if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
        messagebox.showerror("Error", "Please enter a valid email address")
        return

    if firebase_connected:
        try:
            # Check if email already exists
            existing = db.collection("users").where("email", "==", email).get()
            if existing:
                messagebox.showerror("Error", "Email already exists in database!")
                return
            
            # Save to Firebase
            doc_ref = db.collection("users").add({
                "name": name,
                "email": email,
                "timestamp": firestore.SERVER_TIMESTAMP,
                "created_at": datetime.now().isoformat()
            })
            
            messagebox.showinfo("Success", "✅ Data saved to Firebase successfully!")
            
            # Clear form
            entry_name.delete(0, tk.END)
            entry_email.delete(0, tk.END)
            entry_name.focus()
            
            # Refresh display
            load_data()
            
        except Exception as e:
            messagebox.showerror("Save Error", f"Failed to save data:\n{str(e)}")
    else:
        # Demo mode - save locally
        global demo_counter
        demo_data.append({
            "id": demo_counter,
            "name": name,
            "email": email,
            "timestamp": datetime.now()
        })
        demo_counter += 1
        messagebox.showinfo("Success (Demo)", "✅ Data saved locally (Demo Mode)")
        entry_name.delete(0, tk.END)
        entry_email.delete(0, tk.END)
        entry_name.focus()
        load_data()

# ---------------- LOAD DATA ----------------
def load_data():
    # Clear text box
    text_box.delete("1.0", tk.END)
    
    # Show loading message
    text_box.insert(tk.END, "🔄 Loading data...\n\n")
    root.update()
    
    if firebase_connected:
        try:
            # Get data from Firebase
            docs = db.collection("users").order_by("timestamp", direction=firestore.Query.DESCENDING).stream()
            
            count = 0
            for doc in docs:
                data = doc.to_dict()
                
                # Insert record with alternating colors
                text_box.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
                text_box.insert(tk.END, f"📄 NAME: {data.get('name', 'N/A')}\n")
                text_box.insert(tk.END, f"📧 EMAIL: {data.get('email', 'N/A')}\n")
                text_box.insert(tk.END, f"🆔 DOCUMENT ID: {doc.id}\n")
                
                if 'created_at' in data:
                    text_box.insert(tk.END, f"📅 CREATED: {data['created_at']}\n")
                
                text_box.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n")
                count += 1
            
            if count == 0:
                text_box.delete("1.0", tk.END)
                text_box.insert(tk.END, "📭 No data found in Firebase.\n\n")
                text_box.insert(tk.END, "💡 Click 'Save to Firebase' to add some data!\n")
                text_box.insert(tk.END, "💡 Or click 'Add Sample Data' to create test records.\n")
            else:
                text_box.insert(tk.END, f"\n✅ Total Records: {count}\n")
                
            update_status(f"Loaded {count} record(s) from Firebase")
                
        except Exception as e:
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, f"❌ Error loading data: {str(e)}\n\n")
            text_box.insert(tk.END, "Please check your Firebase connection.")
            update_status("Error loading data", "error")
    else:
        # Demo mode - load from local
        if not demo_data:
            text_box.delete("1.0", tk.END)
            text_box.insert(tk.END, "📭 No data available (Demo Mode)\n\n")
            text_box.insert(tk.END, "💡 Click 'Save to Firebase' to add some data!\n")
            text_box.insert(tk.END, "💡 Note: Firebase is not connected, data is local only.\n")
        else:
            text_box.delete("1.0", tk.END)
            for item in demo_data:
                text_box.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
                text_box.insert(tk.END, f"📄 NAME: {item['name']}\n")
                text_box.insert(tk.END, f"📧 EMAIL: {item['email']}\n")
                text_box.insert(tk.END, f"🆔 LOCAL ID: {item['id']}\n")
                text_box.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n")
            text_box.insert(tk.END, f"\n✅ Total Records (Demo): {len(demo_data)}\n")
        update_status(f"Loaded {len(demo_data)} record(s) locally (Demo Mode)")

# ---------------- DELETE SELECTED DATA ----------------
def delete_selected_data():
    try:
        # Get selected text
        if not text_box.tag_ranges(tk.SEL):
            messagebox.showwarning("Warning", 
                "Please select a record to delete:\n"
                "1. Click and drag to select the record\n"
                "2. Make sure to include the Document ID line\n"
                "3. Then click Delete Selected")
            return
        
        selected_text = text_box.get(tk.SEL_FIRST, tk.SEL_LAST)
        
        # Extract document ID
        doc_id_match = re.search(r'DOCUMENT ID: (\w+)', selected_text)
        
        if not doc_id_match:
            messagebox.showwarning("Warning", 
                "Could not find Document ID in selected text.\n\n"
                "Please select the entire record including the Document ID line.")
            return
        
        doc_id = doc_id_match.group(1)
        
        if not firebase_connected:
            messagebox.showwarning("Demo Mode", "Delete operation only works in Firebase mode")
            return
        
        # Confirm deletion
        if messagebox.askyesno("Confirm Delete", 
            f"⚠️ Are you sure you want to delete this document?\n\n"
            f"Document ID: {doc_id}\n\n"
            f"This action cannot be undone!"):
            
            # Delete from Firebase
            db.collection("users").document(doc_id).delete()
            messagebox.showinfo("Success", f"✅ Document '{doc_id}' deleted successfully!")
            load_data()  # Refresh
            update_status(f"Deleted document: {doc_id}")
            
    except tk.TclError:
        messagebox.showwarning("Warning", "Please select text first")
    except Exception as e:
        messagebox.showerror("Delete Error", f"Failed to delete:\n{str(e)}")

# ---------------- DELETE ALL DATA ----------------
def delete_all_data():
    if not firebase_connected:
        messagebox.showwarning("Demo Mode", "Delete operation only works in Firebase mode")
        return
    
    if messagebox.askyesno("Confirm Delete All", 
        "⚠️⚠️⚠️ DANGER: This will DELETE ALL DATA from Firebase! ⚠️⚠️⚠️\n\n"
        "This action cannot be undone!\n\n"
        "Are you ABSOLUTELY sure?"):
        
        try:
            docs = db.collection("users").stream()
            deleted_count = 0
            
            for doc in docs:
                doc.reference.delete()
                deleted_count += 1
            
            messagebox.showinfo("Success", f"✅ Deleted {deleted_count} document(s) from Firebase!")
            load_data()
            update_status(f"Deleted all {deleted_count} records")
            
        except Exception as e:
            messagebox.showerror("Delete Error", f"Failed to delete data:\n{str(e)}")

# ---------------- UPDATE DATA ----------------
def update_data():
    try:
        # Get selected text
        if not text_box.tag_ranges(tk.SEL):
            messagebox.showwarning("Warning", 
                "Please select a record to update:\n"
                "1. Click and drag to select the record\n"
                "2. Make sure to include the Document ID line\n"
                "3. Then click Update Selected")
            return
        
        selected_text = text_box.get(tk.SEL_FIRST, tk.SEL_LAST)
        
        # Extract document ID
        doc_id_match = re.search(r'DOCUMENT ID: (\w+)', selected_text)
        
        if not doc_id_match:
            messagebox.showwarning("Warning", 
                "Could not find Document ID in selected text.\n\n"
                "Please select the entire record including the Document ID line.")
            return
        
        doc_id = doc_id_match.group(1)
        
        if not firebase_connected:
            messagebox.showwarning("Demo Mode", "Update operation only works in Firebase mode")
            return
        
        # Get current data
        doc_ref = db.collection("users").document(doc_id)
        doc = doc_ref.get()
        
        if not doc.exists:
            messagebox.showerror("Error", "Document no longer exists!")
            load_data()
            return
        
        current_data = doc.to_dict()
        
        # Create update window
        update_window = tk.Toplevel(root)
        update_window.title("Update Record")
        update_window.geometry("450x350")
        update_window.configure(bg="black")
        update_window.resizable(False, False)
        
        # Center the window
        update_window.transient(root)
        update_window.grab_set()
        
        # Title
        tk.Label(update_window, text="✏️ Update Document", bg="black", 
                fg="white", font=("Arial", 16, "bold")).pack(pady=15)
        
        # Document ID display
        tk.Label(update_window, text="Document ID:", bg="black", 
                fg="#FFD700", font=("Arial", 10, "bold")).pack()
        tk.Label(update_window, text=doc_id, bg="black", fg="#00FF00", 
                font=("Courier", 10)).pack(pady=5)
        
        # Name field
        tk.Label(update_window, text="Name:", bg="black", fg="white", 
                font=("Arial", 12)).pack(pady=(15,5))
        name_entry = tk.Entry(update_window, font=("Arial", 12), width=35,
                              bg="#2C2C2C", fg="white", insertbackground="white")
        name_entry.insert(0, current_data.get('name', ''))
        name_entry.pack(pady=5)
        
        # Email field
        tk.Label(update_window, text="Email:", bg="black", fg="white", 
                font=("Arial", 12)).pack(pady=(10,5))
        email_entry = tk.Entry(update_window, font=("Arial", 12), width=35,
                               bg="#2C2C2C", fg="white", insertbackground="white")
        email_entry.insert(0, current_data.get('email', ''))
        email_entry.pack(pady=5)
        
        def perform_update():
            new_name = name_entry.get().strip()
            new_email = email_entry.get().strip()
            
            if not new_name or not new_email:
                messagebox.showerror("Error", "Please fill both fields")
                return
            
            # Email validation
            if not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', new_email):
                messagebox.showerror("Error", "Please enter a valid email address")
                return
            
            try:
                # Check if email already exists (excluding current document)
                existing = db.collection("users").where("email", "==", new_email).get()
                for doc_check in existing:
                    if doc_check.id != doc_id:
                        messagebox.showerror("Error", "Email already exists in another record!")
                        return
                
                # Update document
                doc_ref.update({
                    "name": new_name,
                    "email": new_email,
                    "updated_at": datetime.now().isoformat()
                })
                
                messagebox.showinfo("Success", f"✅ Document '{doc_id}' updated successfully!")
                update_window.destroy()
                load_data()
                update_status(f"Updated document: {doc_id}")
                
            except Exception as e:
                messagebox.showerror("Update Error", f"Failed to update:\n{str(e)}")
        
        # Buttons
        button_frame = tk.Frame(update_window, bg="black")
        button_frame.pack(pady=20)
        
        tk.Button(button_frame, text="💾 Update", bg="#28A745", fg="white",
                 font=("Arial", 11, "bold"), command=perform_update, width=12).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="❌ Cancel", bg="#6C757D", fg="white",
                 font=("Arial", 11, "bold"), command=update_window.destroy, width=12).pack(side=tk.LEFT, padx=5)
        
    except tk.TclError:
        messagebox.showwarning("Warning", "Please select text first")
    except Exception as e:
        messagebox.showerror("Update Error", f"Failed to update:\n{str(e)}")

# ---------------- ADD SAMPLE DATA ----------------
def add_sample_data():
    if not firebase_connected:
        messagebox.showwarning("Demo Mode", "Sample data only works in Firebase mode")
        return
    
    samples = [
        ("John Doe", "john@example.com"),
        ("Jane Smith", "jane@example.com"),
        ("Bob Wilson", "bob@example.com"),
        ("Alice Brown", "alice@example.com"),
        ("Charlie Davis", "charlie@example.com")
    ]
    
    try:
        added = 0
        for name, email in samples:
            # Check if email exists
            existing = db.collection("users").where("email", "==", email).get()
            if not existing:
                db.collection("users").add({
                    "name": name,
                    "email": email,
                    "timestamp": firestore.SERVER_TIMESTAMP,
                    "created_at": datetime.now().isoformat()
                })
                added += 1
        
        if added > 0:
            messagebox.showinfo("Success", f"✅ Added {added} sample record(s)!")
            load_data()
        else:
            messagebox.showinfo("Info", "Sample data already exists!")
            
    except Exception as e:
        messagebox.showerror("Error", f"Failed to add sample data:\n{str(e)}")

# ---------------- SEARCH DATA ----------------
def search_data():
    search_term = search_entry.get().strip().lower()
    
    if not search_term:
        load_data()
        return
    
    if not firebase_connected:
        messagebox.showwarning("Demo Mode", "Search only works in Firebase mode")
        return
    
    text_box.delete("1.0", tk.END)
    text_box.insert(tk.END, f"🔍 Searching for: '{search_term}'\n\n")
    
    try:
        # Search by name or email
        docs_name = db.collection("users").where("name", ">=", search_term).where("name", "<=", search_term + "\uf8ff").stream()
        docs_email = db.collection("users").where("email", ">=", search_term).where("email", "<=", search_term + "\uf8ff").stream()
        
        results = []
        doc_ids = set()
        
        for doc in docs_name:
            if doc.id not in doc_ids:
                results.append(doc)
                doc_ids.add(doc.id)
        
        for doc in docs_email:
            if doc.id not in doc_ids:
                results.append(doc)
                doc_ids.add(doc.id)
        
        if not results:
            text_box.insert(tk.END, "❌ No matching records found.\n")
        else:
            for doc in results:
                data = doc.to_dict()
                text_box.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
                text_box.insert(tk.END, f"📄 NAME: {data.get('name', 'N/A')}\n")
                text_box.insert(tk.END, f"📧 EMAIL: {data.get('email', 'N/A')}\n")
                text_box.insert(tk.END, f"🆔 DOCUMENT ID: {doc.id}\n")
                text_box.insert(tk.END, f"━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n")
            
            text_box.insert(tk.END, f"\n✅ Found {len(results)} matching record(s)\n")
        
        update_status(f"Found {len(results)} matching records")
        
    except Exception as e:
        text_box.insert(tk.END, f"❌ Search error: {str(e)}\n")

# ---------------- CLEAR FORM ----------------
def clear_form():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_name.focus()
    update_status("Form cleared")

# ---------------- UPDATE STATUS BAR ----------------
def update_status(message, status_type="info"):
    if status_type == "error":
        status_bar.config(text=f"❌ {message}", fg="#FF6B6B")
    elif status_type == "success":
        status_bar.config(text=f"✅ {message}", fg="#51CF66")
    else:
        status_bar.config(text=f"ℹ️ {message}", fg="#74C0FC")
    
    # Reset after 3 seconds
    root.after(3000, lambda: status_bar.config(
        text="✅ Ready - Select a record to update or delete", fg="white"))

# ---------------- UI SETUP ----------------
root = tk.Tk()
root.title("Firebase Tkinter App - Complete CRUD Operations ✅")
root.geometry("650x800")
root.configure(bg="black")
root.resizable(True, True)

# Set minimum size
root.minsize(600, 700)

# ---------------- STYLES ----------------
style = ttk.Style()
style.theme_use('clam')
style.configure("TButton", font=("Arial", 10))

# ---------------- MAIN CONTAINER ----------------
main_container = tk.Frame(root, bg="black")
main_container.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

# ---------------- TITLE SECTION ----------------
title_frame = tk.Frame(main_container, bg="black")
title_frame.pack(pady=(0, 15))

tk.Label(title_frame, text="🔥 Firebase Tkinter App", bg="black",
         fg="#FF6B6B", font=("Arial", 24, "bold")).pack()

tk.Label(title_frame, text="Complete CRUD Operations with Firebase Firestore", 
         bg="black", fg="#74C0FC", font=("Arial", 10)).pack()

# Connection status
if firebase_connected:
    status_text = "🟢 CONNECTED to Firebase"
    status_color = "#51CF66"
else:
    status_text = "🔴 DEMO MODE - Firebase not connected"
    status_color = "#FF6B6B"

tk.Label(title_frame, text=status_text, bg="black", 
         fg=status_color, font=("Arial", 9, "bold")).pack(pady=5)

# ---------------- INPUT SECTION ----------------
input_frame = tk.LabelFrame(main_container, text="📝 Add New Record", 
                            bg="black", fg="white", font=("Arial", 12, "bold"),
                            padx=20, pady=15)
input_frame.pack(fill=tk.X, pady=(0, 15))

# Name
name_label = tk.Label(input_frame, text="Name:", bg="black", fg="white", 
                      font=("Arial", 11, "bold"))
name_label.grid(row=0, column=0, sticky="w", pady=5)

entry_name = tk.Entry(input_frame, font=("Arial", 12), width=35,
                      bg="#2C2C2C", fg="white", insertbackground="white")
entry_name.grid(row=0, column=1, pady=5, padx=(10, 0))

# Email
email_label = tk.Label(input_frame, text="Email:", bg="black", fg="white", 
                       font=("Arial", 11, "bold"))
email_label.grid(row=1, column=0, sticky="w", pady=5)

entry_email = tk.Entry(input_frame, font=("Arial", 12), width=35,
                       bg="#2C2C2C", fg="white", insertbackground="white")
entry_email.grid(row=1, column=1, pady=5, padx=(10, 0))

# ---------------- SEARCH SECTION ----------------
search_frame = tk.Frame(main_container, bg="black")
search_frame.pack(fill=tk.X, pady=(0, 15))

tk.Label(search_frame, text="🔍 Search:", bg="black", fg="white", 
         font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=(0, 10))

search_entry = tk.Entry(search_frame, font=("Arial", 11), width=30,
                        bg="#2C2C2C", fg="white", insertbackground="white")
search_entry.pack(side=tk.LEFT, padx=(0, 10))
search_entry.bind('<KeyRelease>', lambda e: search_data())

tk.Button(search_frame, text="Clear Search", bg="#6C757D", fg="white",
          font=("Arial", 9), command=load_data).pack(side=tk.LEFT)

# ---------------- BUTTON SECTION ----------------
button_frame = tk.Frame(main_container, bg="black")
button_frame.pack(pady=(0, 15))

# Row 1
btn_save = tk.Button(button_frame, text="💾 Save to Firebase", bg="#28A745", 
                     fg="white", font=("Arial", 10, "bold"), 
                     command=save_data, width=16, height=1)
btn_save.grid(row=0, column=0, padx=5, pady=5)

btn_load = tk.Button(button_frame, text="🔄 Load Data", bg="#007BFF", 
                     fg="white", font=("Arial", 10, "bold"), 
                     command=load_data, width=16, height=1)
btn_load.grid(row=0, column=1, padx=5, pady=5)

btn_sample = tk.Button(button_frame, text="📊 Add Sample Data", bg="#17A2B8", 
                       fg="white", font=("Arial", 10, "bold"), 
                       command=add_sample_data, width=16, height=1)
btn_sample.grid(row=0, column=2, padx=5, pady=5)

# Row 2
btn_update = tk.Button(button_frame, text="✏️ Update Selected", bg="#FFC107", 
                       fg="black", font=("Arial", 10, "bold"), 
                       command=update_data, width=16, height=1)
btn_update.grid(row=1, column=0, padx=5, pady=5)

btn_delete = tk.Button(button_frame, text="🗑️ Delete Selected", bg="#DC3545", 
                       fg="white", font=("Arial", 10, "bold"), 
                       command=delete_selected_data, width=16, height=1)
btn_delete.grid(row=1, column=1, padx=5, pady=5)

btn_delete_all = tk.Button(button_frame, text="⚠️ Delete All Data", bg="#721C24", 
                           fg="white", font=("Arial", 10, "bold"), 
                           command=delete_all_data, width=16, height=1)
btn_delete_all.grid(row=1, column=2, padx=5, pady=5)

# Row 3
btn_clear = tk.Button(button_frame, text="🧹 Clear Form", bg="#6C757D", 
                      fg="white", font=("Arial", 10, "bold"), 
                      command=clear_form, width=16, height=1)
btn_clear.grid(row=2, column=0, padx=5, pady=5)

# ---------------- OUTPUT SECTION ----------------
output_label = tk.Label(main_container, text="📋 Records:", bg="black", 
                        fg="white", font=("Arial", 12, "bold"), anchor="w")
output_label.pack(fill=tk.X, pady=(0, 5))

# Text box with scrollbar
text_frame = tk.Frame(main_container, bg="black")
text_frame.pack(fill=tk.BOTH, expand=True)

text_box = tk.Text(text_frame, height=18, bg="#1E1E1E", fg="#00FF00", 
                   font=("Consolas", 10), wrap=tk.WORD, selectbackground="#264F78")
text_box.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

scrollbar_y = tk.Scrollbar(text_frame, command=text_box.yview)
scrollbar_y.pack(side=tk.RIGHT, fill=tk.Y)
text_box.config(yscrollcommand=scrollbar_y.set)

# Horizontal scrollbar
scrollbar_x = tk.Scrollbar(main_container, orient=tk.HORIZONTAL, command=text_box.xview)
scrollbar_x.pack(fill=tk.X)
text_box.config(xscrollcommand=scrollbar_x.set)

# ---------------- STATUS BAR ----------------
status_bar = tk.Label(root, text="✅ Ready - Select a record to update or delete", 
                      bg="#2C2C2C", fg="white", font=("Arial", 9), 
                      anchor="w", padx=10)
status_bar.pack(side=tk.BOTTOM, fill=tk.X)

# ---------------- INSTRUCTION LABEL ----------------
instructions = tk.Label(main_container, 
    text="💡 Tip: Click and drag to select a record → Use Update or Delete Selected\n"
         "💡 Tip: Start typing in search box to filter records\n"
         "💡 Tip: Press ENTER to save, F5 to refresh, DELETE to delete selected",
    bg="black", fg="#FFD700", font=("Arial", 8), justify=tk.LEFT)
instructions.pack(pady=(10, 0))

# ---------------- KEYBOARD SHORTCUTS ----------------
def on_enter(event):
    save_data()

def on_f5(event):
    load_data()

def on_delete(event):
    delete_selected_data()

def on_ctrl_s(event):
    save_data()
    return "break"

def on_ctrl_r(event):
    load_data()
    return "break"

root.bind('<Return>', on_enter)
root.bind('<F5>', on_f5)
root.bind('<Delete>', on_delete)
root.bind('<Control-s>', on_ctrl_s)
root.bind('<Control-r>', on_ctrl_r)

# ---------------- INITIAL LOAD ----------------
def initialize():
    root.after(100, load_data)

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    initialize()
    root.mainloop()
