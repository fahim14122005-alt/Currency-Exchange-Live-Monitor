import tkinter as tk
from tkinter import messagebox
import requests

# Function to connect with live API and fetch current market rates
def get_live_market_data():
    try:
        # Standard API endpoint for real-time exchange accuracy
        api_url = "https://open.er-api.com/v6/latest/USD"
        data_stream = requests.get(api_url).json()
        return data_stream['rates']['TRY'], data_stream['rates']['BDT']
    except Exception:
        return None, None

# Core calculation logic for currency conversion
def convert_now():
    try_val, bdt_val = get_live_market_data()
    if try_val is None:
        messagebox.showerror("Connection Error", "Please check your internet connection for live rates.")
        return
        
    try:
        user_amount = float(entry_box.get())
        # Mode selection: USD to TRY or TRY to BDT
        if mode_var.get() == 1:
            final_res = user_amount * try_val
            output_label.config(text=f"{user_amount:,.2f} USD = {final_res:,.2f} TRY", fg="#004d00")
        else:
            # Formula: (BDT/TRY) cross rate calculation
            exchange_factor = bdt_val / try_val
            final_res = user_amount * exchange_factor
            output_label.config(text=f"{user_amount:,.2f} TRY = {final_res:,.2f} BDT", fg="#004d00")
    except ValueError:
        messagebox.showerror("Input Error", "Invalid input! Please enter a numeric amount.")

# Clear function to reset the user interface
def clear_reset():
    entry_box.delete(0, tk.END)
    output_label.config(text="")
    entry_box.focus()

# Verified Developer Profile with Left Alignment
def show_developer_proof():
    # Content structured for mobile screen compatibility [cite: 2025-12-22]
    proof_content = (
        "Project: USD-TRY-BDT Live Monitor\n"
        "Developer: Jakaria Fahim\n"
        "Email: fahim14122005@gmail.com\n\n"
        "Logic & Formula:\n"
        "1. Current (TRY to BDT) & (USD to TRY) rate\n"
        "2. Fetching live data via API request\n"
        "3. GUI built with Tkinter Library"
    )
    # Using a simple message box which standardizes left alignment on Android
    messagebox.showinfo("Developer Proof", proof_content)

# Main Application Window Initialization
root = tk.Tk()
root.title("USD-TRY-BDT Live Monitor")
root.geometry("400x650")

# MAIN BACKGROUND: Same as Developer Proof box color
# Using #D3D3D3 (Silver/Grayish tone) for a professional look
root.configure(bg="#D3D3D3") 

# HEADER: Bold, Deep Green and compact
tk.Label(root, text="USD-TRY-BDT Live Monitor", 
         font=("Arial", 14, "bold"), 
         bg="#D3D3D3", fg="#004d00").pack(pady=25)

# INPUT SECTION
tk.Label(root, text="Enter Amount to Exchange:", bg="#D3D3D3", font=("Arial", 10, "bold")).pack()
entry_box = tk.Entry(root, font=("Arial", 16), justify='center', bd=1, relief="solid")
entry_box.pack(pady=10, ipady=10, padx=40, fill='x')

# RADIO BUTTONS FOR SELECTION
mode_var = tk.IntVar(value=1)
tk.Radiobutton(root, text="USD to Turkish Lira (TRY)", variable=mode_var, value=1, 
               bg="#D3D3D3", font=("Arial", 10)).pack(anchor="w", padx=65)
tk.Radiobutton(root, text="Turkish Lira (TRY) to BDT", variable=mode_var, value=2, 
               bg="#D3D3D3", font=("Arial", 10)).pack(anchor="w", padx=65)

# CONVERT BUTTON: Professional Blue
tk.Button(root, text="Convert Now", command=convert_now, 
          bg="#004080", fg="white", font=("Arial", 12, "bold"), bd=0).pack(pady=20, ipady=12, padx=60, fill='x')

# CLEAR/RESET: Small Yellow (1/4th of Convert button)
tk.Button(root, text="Clear/Reset", command=clear_reset, 
          bg="#FFCC00", fg="black", font=("Arial", 9, "bold"), width=12, bd=0).pack(pady=5)

# OUTPUT DISPLAY: Deep Green
output_label = tk.Label(root, text="", font=("Arial", 15, "bold"), bg="#D3D3D3", fg="#004d00")
output_label.pack(pady=35)

# FOOTER: Verified Profile Access [cite: 2025-12-22]
tk.Button(root, text="Verified Developer Profile", command=show_developer_proof, 
          bg="#333", fg="white", font=("Arial", 9), relief="flat").pack(side="bottom", pady=25)

root.mainloop()
