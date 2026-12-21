# =========================================================
# Bollywood & Hollywood Movies App 2026
# Python Tkinter Full Project
# 100% Working GUI Application
# =========================================================

import tkinter as tk
from tkinter import ttk, messagebox
import webbrowser
from datetime import datetime

# =========================================================
# MAIN WINDOW
# =========================================================

root = tk.Tk()
root.title("🎬 Movies App 2026")
root.geometry("1300x750")
root.configure(bg="#0f0f0f")

# =========================================================
# MOVIES DATABASE
# =========================================================

movies = [

    {
        "name": "Jawan",
        "year": "2023",
        "genre": "Action",
        "hero": "Shah Rukh Khan",
        "rating": "8.5",
        "industry": "Bollywood",
        "description": "Action blockbuster movie.",
        "link": "https://www.youtube.com/results?search_query=jawan+trailer"
    },

    {
        "name": "Pathaan",
        "year": "2023",
        "genre": "Action",
        "hero": "Shah Rukh Khan",
        "rating": "8.2",
        "industry": "Bollywood",
        "description": "Spy thriller movie.",
        "link": "https://www.youtube.com/results?search_query=pathaan+trailer"
    },

    {
        "name": "Animal",
        "year": "2023",
        "genre": "Drama",
        "hero": "Ranbir Kapoor",
        "rating": "8.4",
        "industry": "Bollywood",
        "description": "Crime drama movie.",
        "link": "https://www.youtube.com/results?search_query=animal+trailer"
    },

    {
        "name": "Pushpa",
        "year": "2021",
        "genre": "Action",
        "hero": "Allu Arjun",
        "rating": "8.8",
        "industry": "Indian Cinema",
        "description": "Mass action entertainer.",
        "link": "https://www.youtube.com/results?search_query=pushpa+trailer"
    },

    {
        "name": "KGF Chapter 2",
        "year": "2022",
        "genre": "Action",
        "hero": "Yash",
        "rating": "9.0",
        "industry": "Indian Cinema",
        "description": "Gangster action movie.",
        "link": "https://www.youtube.com/results?search_query=kgf+chapter+2+trailer"
    },

    {
        "name": "3 Idiots",
        "year": "2009",
        "genre": "Comedy",
        "hero": "Aamir Khan",
        "rating": "9.3",
        "industry": "Bollywood",
        "description": "Educational comedy movie.",
        "link": "https://www.youtube.com/results?search_query=3+idiots+trailer"
    },

    {
        "name": "Dangal",
        "year": "2016",
        "genre": "Sports",
        "hero": "Aamir Khan",
        "rating": "9.1",
        "industry": "Bollywood",
        "description": "Sports drama movie.",
        "link": "https://www.youtube.com/results?search_query=dangal+trailer"
    },

    {
        "name": "Avengers Endgame",
        "year": "2019",
        "genre": "Sci-Fi",
        "hero": "Robert Downey Jr.",
        "rating": "9.5",
        "industry": "Hollywood",
        "description": "Marvel superhero movie.",
        "link": "https://www.youtube.com/results?search_query=avengers+endgame+trailer"
    },

    {
        "name": "Spider-Man No Way Home",
        "year": "2021",
        "genre": "Sci-Fi",
        "hero": "Tom Holland",
        "rating": "9.0",
        "industry": "Hollywood",
        "description": "Spider-Man multiverse movie.",
        "link": "https://www.youtube.com/results?search_query=spiderman+no+way+home+trailer"
    },

    {
        "name": "Batman",
        "year": "2022",
        "genre": "Action",
        "hero": "Robert Pattinson",
        "rating": "8.7",
        "industry": "Hollywood",
        "description": "Dark superhero movie.",
        "link": "https://www.youtube.com/results?search_query=batman+2022+trailer"
    },

    {
        "name": "Fast X",
        "year": "2023",
        "genre": "Action",
        "hero": "Vin Diesel",
        "rating": "8.1",
        "industry": "Hollywood",
        "description": "Racing action movie.",
        "link": "https://www.youtube.com/results?search_query=fast+x+trailer"
    }

]

# =========================================================
# TITLE
# =========================================================

title = tk.Label(
    root,
    text="🎥 Bollywood & Hollywood Movies App 2026",
    font=("Arial", 28, "bold"),
    fg="gold",
    bg="#0f0f0f"
)

title.pack(pady=15)

# =========================================================
# TIME
# =========================================================

time_label = tk.Label(
    root,
    font=("Arial", 14),
    fg="white",
    bg="#0f0f0f"
)

time_label.pack()

def update_time():
    current = datetime.now().strftime("%d-%m-%Y  %I:%M:%S %p")
    time_label.config(text=current)
    root.after(1000, update_time)

update_time()

# =========================================================
# SEARCH FRAME
# =========================================================

search_frame = tk.Frame(root, bg="#0f0f0f")
search_frame.pack(pady=15)

search_label = tk.Label(
    search_frame,
    text="Search Movie:",
    font=("Arial", 15, "bold"),
    fg="white",
    bg="#0f0f0f"
)

search_label.grid(row=0, column=0, padx=10)

search_var = tk.StringVar()

search_entry = tk.Entry(
    search_frame,
    textvariable=search_var,
    font=("Arial", 14),
    width=35
)

search_entry.grid(row=0, column=1, padx=10)

# =========================================================
# TREEVIEW
# =========================================================

columns = (
    "Movie",
    "Year",
    "Genre",
    "Hero",
    "Industry",
    "Rating"
)

tree = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=18
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=180)

tree.pack(pady=20)

# =========================================================
# FUNCTIONS
# =========================================================

def load_movies(movie_data):

    tree.delete(*tree.get_children())

    for movie in movie_data:

        tree.insert(
            "",
            tk.END,
            values=(
                movie["name"],
                movie["year"],
                movie["genre"],
                movie["hero"],
                movie["industry"],
                movie["rating"]
            )
        )

# =========================================================
# SEARCH MOVIE
# =========================================================

def search_movie():

    query = search_var.get().lower()

    filtered = []

    for movie in movies:

        if query in movie["name"].lower():
            filtered.append(movie)

    load_movies(filtered)

# =========================================================
# SHOW DETAILS
# =========================================================

def show_details():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a movie"
        )
        return

    values = tree.item(selected, "values")

    movie_name = values[0]

    for movie in movies:

        if movie["name"] == movie_name:

            info = f"""

🎬 Movie Name : {movie['name']}

📅 Year : {movie['year']}

🎭 Genre : {movie['genre']}

⭐ Hero : {movie['hero']}

🏢 Industry : {movie['industry']}

🔥 Rating : {movie['rating']}/10

📝 Description :
{movie['description']}

"""

            messagebox.showinfo(
                "Movie Details",
                info
            )

# =========================================================
# WATCH TRAILER
# =========================================================

def watch_trailer():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a movie"
        )
        return

    values = tree.item(selected, "values")

    movie_name = values[0]

    for movie in movies:

        if movie["name"] == movie_name:

            webbrowser.open(movie["link"])

# =========================================================
# ADD MOVIE
# =========================================================

def add_movie():

    top = tk.Toplevel(root)
    top.title("Add Movie")
    top.geometry("400x550")
    top.config(bg="#1e1e1e")

    labels = [
        "Movie Name",
        "Year",
        "Genre",
        "Hero",
        "Industry",
        "Rating",
        "Description",
        "Trailer Link"
    ]

    entries = []

    for text in labels:

        lbl = tk.Label(
            top,
            text=text,
            font=("Arial", 12, "bold"),
            fg="white",
            bg="#1e1e1e"
        )

        lbl.pack(pady=5)

        ent = tk.Entry(
            top,
            width=35,
            font=("Arial", 12)
        )

        ent.pack(pady=5)

        entries.append(ent)

    def save_movie():

        movie = {

            "name": entries[0].get(),
            "year": entries[1].get(),
            "genre": entries[2].get(),
            "hero": entries[3].get(),
            "industry": entries[4].get(),
            "rating": entries[5].get(),
            "description": entries[6].get(),
            "link": entries[7].get()
        }

        movies.append(movie)

        load_movies(movies)

        messagebox.showinfo(
            "Success",
            "Movie Added Successfully"
        )

        top.destroy()

    save_btn = tk.Button(
        top,
        text="Add Movie",
        font=("Arial", 12, "bold"),
        bg="green",
        fg="white",
        width=20,
        command=save_movie
    )

    save_btn.pack(pady=20)

# =========================================================
# DELETE MOVIE
# =========================================================

def delete_movie():

    selected = tree.focus()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a movie"
        )
        return

    values = tree.item(selected, "values")

    movie_name = values[0]

    for movie in movies:

        if movie["name"] == movie_name:

            movies.remove(movie)

            break

    load_movies(movies)

    messagebox.showinfo(
        "Deleted",
        "Movie Deleted Successfully"
    )

# =========================================================
# SHOW ALL
# =========================================================

def show_all():
    load_movies(movies)

# =========================================================
# EXIT APP
# =========================================================

def exit_app():

    result = messagebox.askyesno(
        "Exit",
        "Do you want to exit?"
    )

    if result:
        root.destroy()

# =========================================================
# BUTTON FRAME
# =========================================================

button_frame = tk.Frame(root, bg="#0f0f0f")
button_frame.pack(pady=10)

buttons = [

    ("🔍 Search", "orange", "black", search_movie),
    ("📄 Details", "skyblue", "black", show_details),
    ("▶ Trailer", "green", "white", watch_trailer),
    ("➕ Add Movie", "purple", "white", add_movie),
    ("🗑 Delete", "red", "white", delete_movie),
    ("📋 Show All", "gold", "black", show_all),
    ("❌ Exit", "black", "white", exit_app)

]

for index, (text, bg, fg, cmd) in enumerate(buttons):

    btn = tk.Button(
        button_frame,
        text=text,
        bg=bg,
        fg=fg,
        font=("Arial", 11, "bold"),
        width=15,
        command=cmd
    )

    btn.grid(row=0, column=index, padx=8, pady=10)

# =========================================================
# FOOTER
# =========================================================

footer = tk.Label(
    root,
    text="Developed using Python Tkinter 🎬",
    font=("Arial", 12),
    fg="lightgray",
    bg="#0f0f0f"
)

footer.pack(side=tk.BOTTOM, pady=10)

# =========================================================
# LOAD MOVIES
# =========================================================

load_movies(movies)

# =========================================================
# RUN APP
# =========================================================

root.mainloop()