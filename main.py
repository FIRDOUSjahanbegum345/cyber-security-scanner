import tkinter as tk
from tkinter import messagebox
import requests

# Window
root = tk.Tk()
root.title("Cyber Security Scanner")
root.geometry("700x500")
root.configure(bg="black")

# Title
title = tk.Label(
    root,
    text="CYBER SECURITY SCANNER",
    font=("Arial", 20, "bold"),
    bg="black",
    fg="lime"
)
title.pack(pady=20)

# URL Label
label = tk.Label(
    root,
    text="Enter Website URL",
    font=("Arial", 14),
    bg="black",
    fg="white"
)
label.pack()

# URL Entry
url_entry = tk.Entry(
    root,
    width=50,
    font=("Arial", 14)
)
url_entry.pack(pady=10)

# Output Box
output = tk.Text(
    root,
    width=80,
    height=18,
    bg="#111111",
    fg="lime",
    font=("Consolas", 11)
)
output.pack(pady=20)

# Scan Function
def start_scan():

    output.delete("1.0", tk.END)

    url = url_entry.get()

    if url == "":
        messagebox.showerror("Error", "Please Enter URL")
        return

    try:

        response = requests.get(url)

        output.insert(tk.END, "===== SECURITY SCAN REPORT =====\n\n")

        output.insert(tk.END, f"Website : {url}\n")
        output.insert(tk.END, f"Status Code : {response.status_code}\n\n")

        # Headers Check
        output.insert(tk.END, "Checking Security Headers...\n\n")

        headers = response.headers

        security_headers = [
            "Content-Security-Policy",
            "X-Frame-Options",
            "X-XSS-Protection",
            "Strict-Transport-Security"
        ]

        for header in security_headers:

            if header in headers:
                output.insert(tk.END, f"[SECURE] {header} Found\n")

            else:
                output.insert(tk.END, f"[WARNING] {header} Missing\n")

        output.insert(tk.END, "\nScan Completed Successfully!")

    except Exception as e:

        output.insert(tk.END, f"\nError : {e}")

# Scan Button
scan_button = tk.Button(
    root,
    text="START SCAN",
    command=start_scan,
    font=("Arial", 14, "bold"),
    bg="lime",
    fg="black",
    padx=20,
    pady=10
)
scan_button.pack()

# Run
root.mainloop()
