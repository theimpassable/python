import tkinter as tk
from tkinter import ttk

class UserWindow:
    def __init__(self, root, user_obj, on_logout):
        self.root = root
        self.user = user_obj
        self.on_logout = on_logout
        self.root.title(f"Профиль пользователя")
        self.root.geometry("450x350")
        self.root.resizable(False, False)
        self.create_widgets()
    
    def create_widgets(self):
        tk.Label(self.root, text=f"Профиль: {self.user.name}", 
                 font=("Arial", 14, "bold")).pack(pady=10)
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        fields = [
            ("Имя:", self.user.name),
            ("Возраст:", self.user.age),
            ("Город:", self.user.city),
            ("Телефон:", self.user.phone),
            ("Почта:", self.user.email)
        ]
        
        for i, (label_text, value) in enumerate(fields):
            tk.Label(frame, text=label_text, font=("Arial", 10)).grid(
                row=i, column=0, sticky='w', pady=5, padx=5
            )
            
            display_text = str(value) if value else "Не указано"
            tk.Label(frame, text=display_text, font=("Arial", 10), 
                    relief="solid", width=30, anchor='w', bg="white").grid(
                row=i, column=1, pady=5, padx=5, sticky='w'
            )
        
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        btn_logout = tk.Button(btn_frame, text="Выйти из профиля", 
                               command=self.logout, bg="#f44336", fg="white",
                               font=("Arial", 10), width=20)
        btn_logout.pack()
    
    def logout(self):
        self.root.destroy()
        self.on_logout()