#!/usr/bin/env python3
"""
Test simple de l'interface principale avec UltraMsg
"""

import customtkinter as ctk
from tkinter import messagebox

# Configuration
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class SimpleApp:
    def __init__(self):
        self.root = ctk.CTk()
        self.root.title("🔍 WhatsApp Scanner - Test UltraMsg")
        self.root.geometry("600x400")
        
        self.setup_ui()
    
    def setup_ui(self):
        # Frame principal
        main_frame = ctk.CTkFrame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Titre
        title = ctk.CTkLabel(main_frame, text="WhatsApp Scanner avec UltraMsg", 
                           font=ctk.CTkFont(size=20, weight="bold"))
        title.pack(pady=20)
        
        # Bouton de configuration UltraMsg
        config_btn = ctk.CTkButton(
            main_frame,
            text="⚙️ Configuration UltraMsg",
            command=self.open_ultramsg_config,
            height=40,
            width=200,
            fg_color="purple",
            hover_color="darkviolet"
        )
        config_btn.pack(pady=20)
        
        # Statut
        self.status_label = ctk.CTkLabel(main_frame, text="Cliquez sur Configuration pour configurer UltraMsg")
        self.status_label.pack(pady=10)
    
    def open_ultramsg_config(self):
        """Ouvre la fenêtre de configuration UltraMsg (version simplifiée)"""
        config_window = ctk.CTkToplevel(self.root)
        config_window.title("⚙️ Configuration UltraMsg")
        config_window.geometry("400x300")
        config_window.transient(self.root)
        config_window.grab_set()
        
        # Titre
        title_label = ctk.CTkLabel(
            config_window, 
            text="🔧 Configuration UltraMsg API",
            font=ctk.CTkFont(size=18, weight="bold")
        )
        title_label.pack(pady=20)
        
        # Instructions
        instructions = """
Pour utiliser UltraMsg:
1. Créez un compte sur https://ultramsg.com
2. Créez une instance WhatsApp  
3. Récupérez votre Instance ID et Token
        """
        
        info_label = ctk.CTkLabel(config_window, text=instructions)
        info_label.pack(pady=10)
        
        # Instance ID
        ctk.CTkLabel(config_window, text="Instance ID:").pack(anchor="w", padx=20)
        instance_id_entry = ctk.CTkEntry(config_window, placeholder_text="instance12345", width=300)
        instance_id_entry.pack(padx=20, pady=5)
        
        # Token
        ctk.CTkLabel(config_window, text="Token:").pack(anchor="w", padx=20)
        token_entry = ctk.CTkEntry(config_window, placeholder_text="Votre token", width=300, show="*")
        token_entry.pack(padx=20, pady=5)
        
        # Boutons
        buttons_frame = ctk.CTkFrame(config_window)
        buttons_frame.pack(pady=20)
        
        def save_test():
            instance_id = instance_id_entry.get()
            token = token_entry.get()
            
            if instance_id and token:
                messagebox.showinfo("Test", f"✅ Configuration enregistrée!\\nInstance: {instance_id}\\nToken: {token[:10]}...")
                self.status_label.configure(text=f"✅ UltraMsg configuré: {instance_id}")
                config_window.destroy()
            else:
                messagebox.showwarning("Erreur", "Veuillez remplir tous les champs")
        
        save_btn = ctk.CTkButton(buttons_frame, text="💾 Sauvegarder", command=save_test)
        save_btn.pack(side="left", padx=10)
        
        cancel_btn = ctk.CTkButton(buttons_frame, text="❌ Annuler", command=config_window.destroy, fg_color="gray")
        cancel_btn.pack(side="left", padx=10)
    
    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    app = SimpleApp()
    print("✅ Application de test lancée - essayez le bouton Configuration UltraMsg")
    app.run()