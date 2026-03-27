import tkinter as tk
from tkinter import messagebox
import requests

# Live API integration for real-time exchange rates
def get_live_market_data():
    try:
        api_url = "https://open.er-api.com/v6/latest/USD"
        response = requests.get(api_url).json()
        return response['rates']['RON'], response['rates']['BDT']
    except Exception:
        return None, None

# Main conversion logic
def convert_now():
    ron_rate, bdt_rate = get_live_market_data()
    
    if ron_rate is None:
        messagebox.showerror("Connection Error", "Please check your internet connection for live rates.")
        return
        
    try:
        user_amount = float(entry_box.get())
        if mode_var.get() == 1:
            # USD to Romanian Leu (RON)
            final_res = user_amount * ron_rate
            output_label.config(text=str(user_amount) + " USD = " + str(round(final_res, 2)) + " RON", fg="#004d00")
        else:
            # Romanian Leu (RON) to BDT
            exchange_factor = bdt_rate / ron_rate
            final_res = user_amount * exchange_factor
            output_label.config(text=str(user_amount) + " RON = " + str(round(final_res, 2)) + " BDT", fg="#004d00")
    except ValueError:
        messagebox.showerror("Input Error", "Invalid input! Please enter a numeric amount.")

# Function to reset the interface
def clear_reset():
    entry_box.delete(0, tk.END)
    output_label.config(text="")
    entry_box.focus()

# Verified Developer Profile Information
def show_developer_proof():
    proof_content = (
        "Project: Ro-Currency Connect\n"
        "Developer: Jakaria Fahim\n"
        "Email: fahim14122005@gmail.com\n\n"
        "Technical Highlights:\n"
        "1. Real-time RON-BDT exchange monitoring\n"
        "2. Live data fetching via JSON API\n"
        "3. Mobile-optimized GUI using Tkinter"
    )
    messagebox.showinfo("Developer Proof", proof_content)

# GUI Initialization
root = tk.Tk()
root.title("Ro-Currency Connect")
root.geometry("400x650")
root.configure(bg="#D3D3D3") 

# Header Section
tk.Label(root, text="Ro-Currency Connect", 
         font=("Arial", 16, "bold"), 
         bg="#D3D3D3", fg="#004d00").pack(pady=25)

# Input Field
tk.Label(root, text="Enter Amount to Exchange:", bg="#D3D3D3", font=("Arial", 10, "bold")).pack()
entry_box = tk.Entry(root, font=("Arial", 16), justify='center', bd=1, relief="solid")
entry_box.pack(pady=10, ipady=10, padx=40, fill='x')

# Selection Mode
mode_var = tk.IntVar(value=1)
tk.Radiobutton(root, text="USD to Romanian Leu (RON)", variable=mode_var, value=1, 
               bg="#D3D3D3", font=("Arial", 10)).pack(anchor="w", padx=65)
tk.Radiobutton(root, text="Romanian Leu (RON) to BDT", variable=mode_var, value=2, 
               bg="#D3D3D3", font=("Arial", 10)).pack(anchor="w", padx=65)

# Primary Buttons
tk.Button(root, text="Convert Now", command=convert_now, 
          bg="#004080", fg="white", font=("Arial", 12, "bold"), bd=0).pack(pady=20, ipady=12, padx=60, fill='x')

tk.Button(root, text="Clear/Reset", command=clear_reset, 
          bg="#FFCC00", fg="black", font=("Arial", 9, "bold"), width=12, bd=0).pack(pady=5)

# Result Output
output_label = tk.Label(root, text="", font=("Arial", 15, "bold"), bg="#D3D3D3", fg="#004d00")
output_label.pack(pady=35)

# Developer Verification Access
tk.Button(root, text="Verified Developer Profile", command=show_developer_proof, 
          bg="#333", fg="white", font=("Arial", 9), relief="flat").pack(side="bottom", pady=25)

root.mainloop()
