"""Optimized: reuse a requests Session (connection pooling), timeout so the
UI never hangs forever, graceful error message instead of a crash."""
import tkinter as tk

import requests

session = requests.Session()


def get_quote():
    try:
        r = session.get("https://api.kanye.rest/", timeout=5)
        r.raise_for_status()
        text = r.json()["quote"]
    except requests.RequestException:
        text = "Could not fetch a quote — check your connection."
    canvas.itemconfig(quote_text, text=text)


window = tk.Tk()
window.title("Kanye Says...")
window.config(padx=50, pady=50)
canvas = tk.Canvas(width=300, height=414)
background_img = tk.PhotoImage(file="background.png")
canvas.create_image(150, 207, image=background_img)
quote_text = canvas.create_text(150, 207, text="Kanye Quote Goes HERE",
                                width=250, font=("Arial", 20, "bold"), fill="white")
canvas.grid(row=0, column=0)
kanye_img = tk.PhotoImage(file="kanye.png")
tk.Button(image=kanye_img, highlightthickness=0, command=get_quote).grid(row=1, column=0)
window.mainloop()
