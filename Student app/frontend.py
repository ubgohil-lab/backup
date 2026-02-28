import tkinter as tk
from tkinter import messagebox
import requests

BASE_URL = "http://127.0.0.1:5000"

root = tk.Tk()
root.title("Student App")
root.geometry("400x350")

# ---------------- FUNCTIONS ----------------

def register():
    data = {
        "s_id": entry_id.get(),
        "s_name": entry_name.get(),
        "age": entry_age.get(),
        "password": entry_pass.get()
    }
    
    response = requests.post(f"{BASE_URL}/register", json=data)
    messagebox.showinfo("Response", response.json()["message"])

def login():
    data = {
        "s_id": entry_id.get(),
        "password": entry_pass.get()
    }
    
    response = requests.post(f"{BASE_URL}/login", json=data)
    
    if response.status_code == 200:
        show_home()
    else:
        messagebox.showerror("Error", response.json()["message"])

def show_home():
    clear_screen()
    tk.Label(root, text="Welcome Home 🎉", font=("Arial", 20)).pack(pady=50)

def clear_screen():
    for widget in root.winfo_children():
        widget.destroy()

# ---------------- REGISTRATION / LOGIN UI ----------------

tk.Label(root, text="Student ID").pack()
entry_id = tk.Entry(root)
entry_id.pack()

tk.Label(root, text="Student Name").pack()
entry_name = tk.Entry(root)
entry_name.pack()

tk.Label(root, text="Age").pack()
entry_age = tk.Entry(root)
entry_age.pack()

tk.Label(root, text="Password").pack()
entry_pass = tk.Entry(root, show="*")
entry_pass.pack()

tk.Button(root, text="Register", command=register).pack(pady=10)
tk.Button(root, text="Login", command=login).pack()

root.mainloop()