#!/usr/bin/env python3
import customtkinter as ctk

# Test simple
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Test WhatsApp Scanner")
app.geometry("400x300")

label = ctk.CTkLabel(app, text="WhatsApp Scanner Test", font=ctk.CTkFont(size=20))
label.pack(pady=20)

button = ctk.CTkButton(app, text="Fermer", command=app.quit)
button.pack(pady=10)

print("Application lancée - fermez la fenêtre pour continuer")
app.mainloop()
print("Application fermée")