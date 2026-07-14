import tkinter as tk
from tkinter import messagebox, ttk
from weak_password import check_password_strength
import random
import string


# ---------------- WINDOW ---------------- #

window = tk.Tk()
window.title("Password Strength Analyzer")
window.geometry("650x560")
window.configure(bg="#F5F7FA")
window.resizable(False, False)


# ---------------- STYLE ---------------- #

style = ttk.Style()
style.theme_use("default")

style.configure(
    "Strength.Horizontal.TProgressbar",
    thickness=18
)


# ---------------- FUNCTIONS ---------------- #

def analyze_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a password!"
        )
        return


    strength, score, suggestions = check_password_strength(password)

    progress["value"] = score


    if strength == "Weak":
        style.configure(
            "Strength.Horizontal.TProgressbar",
            background="#FF4D4D"
        )

    elif strength == "Medium":
        style.configure(
            "Strength.Horizontal.TProgressbar",
            background="#FF9800"
        )

    elif strength == "Strong":
        style.configure(
            "Strength.Horizontal.TProgressbar",
            background="#2196F3"
        )

    else:
        style.configure(
            "Strength.Horizontal.TProgressbar",
            background="#2E7D32"
        )


    colors = {
        "Weak": "#FF4D4D",
        "Medium": "#FF9800",
        "Strong": "#2196F3",
        "Very Strong": "#2E7D32",
        "Excellent": "#2E7D32"
    }


    result_label.config(
        text=f"Strength: {strength}\nScore: {score}/5",
        fg=colors.get(strength, "black")
    )


    if suggestions:

        suggestion_label.config(
            text="\n".join("❌ " + s for s in suggestions),
            fg="black"
        )

    else:

        suggestion_label.config(
            text="✅ Excellent! Your password is very strong.",
            fg="#2E7D32"
        )



def toggle_password():

    if show_password.get():
        password_entry.config(show="")

    else:
        password_entry.config(show="*")



# -------- MISSION 3 -------- #

def generate_password():

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*"
    )

    password = "".join(
        random.choice(characters)
        for i in range(12)
    )

    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)



# ---------------- CARD ---------------- #

card = tk.Frame(
    window,
    bg="white",
    bd=2,
    relief="groove",
    padx=30,
    pady=25
)

card.pack(pady=25)



# ---------------- TITLE ---------------- #

title = tk.Label(
    card,
    text="🔒 Password Strength Analyzer",
    font=("Segoe UI",20,"bold"),
    bg="white",
    fg="#1E3A8A"
)

title.pack(pady=10)



password_label = tk.Label(
    card,
    text="Enter Password",
    font=("Segoe UI",11),
    bg="white"
)

password_label.pack(anchor="w")



password_entry = tk.Entry(
    card,
    width=35,
    show="*",
    font=("Segoe UI",13)
)

password_entry.pack(pady=8)



show_password = tk.BooleanVar()


show_checkbox = tk.Checkbutton(
    card,
    text="Show Password",
    variable=show_password,
    command=toggle_password,
    bg="white",
    font=("Segoe UI",10)
)

show_checkbox.pack(anchor="w")



# Analyze button

analyze_button = tk.Button(
    card,
    text="Analyze Password",
    command=analyze_password,
    bg="#2563EB",
    fg="white",
    width=22,
    font=("Segoe UI",11,"bold"),
    cursor="hand2"
)

analyze_button.pack(pady=10)



# Generate button (Mission 3)

generate_button = tk.Button(
    card,
    text="Generate Strong Password",
    command=generate_password,
    bg="#16A34A",
    fg="white",
    width=22,
    font=("Segoe UI",11,"bold"),
    cursor="hand2"
)

generate_button.pack(pady=5)



result_label = tk.Label(
    card,
    text="",
    font=("Segoe UI",14,"bold"),
    bg="white"
)

result_label.pack()



progress = ttk.Progressbar(
    card,
    style="Strength.Horizontal.TProgressbar",
    orient="horizontal",
    length=300,
    mode="determinate",
    maximum=5
)

progress.pack(pady=10)



suggestion_label = tk.Label(
    card,
    text="",
    bg="white",
    justify="left",
    wraplength=500,
    font=("Segoe UI",10)
)

suggestion_label.pack(pady=15)



footer = tk.Label(
    window,
    text="Version 3.0",
    bg="#F5F7FA",
    fg="gray",
    font=("Segoe UI",9)
)

footer.pack()



window.mainloop()