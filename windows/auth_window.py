import json
import tkinter as tk
from tkinter import messagebox
from models.user import User
from windows.user_window import UserWindow
from windows.registration_window import RegistrationWindow

class AuthWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Авторизация")
        self.root.geometry("300x300")
        self.root.resizable(False, False)
        self.create_widgets()
    
    def create_widgets(self):
        tk.Label(self.root, text="Авторизация", font=("Arial", 14, "bold")).pack(pady=(20, 10))
        
        tk.Label(self.root, text="Логин:").pack(pady=(10, 5))
        self.entry_login = tk.Entry(self.root, width=30)
        self.entry_login.pack()
        
        tk.Label(self.root, text="Пароль:").pack(pady=(10, 5))
        self.entry_password = tk.Entry(self.root, width=30, show="*")
        self.entry_password.pack()
        
        btn_login = tk.Button(self.root, text="Войти", command=self.login, width=20)
        btn_login.pack(pady=10)
        
        btn_register = tk.Button(self.root, text="Регистрация", command=self.open_registration, width=20)
        btn_register.pack(pady=5)
        
        self.entry_password.bind('<Return>', lambda e: self.login())
    
    def open_registration(self):
        self.root.withdraw()
        reg_root = tk.Toplevel(self.root)
        RegistrationWindow(reg_root, self.show_auth_window)
    
    def show_auth_window(self):
        self.root.deiconify()
    
    def login(self):
        login = self.entry_login.get().strip()
        password = self.entry_password.get().strip()
        
        if not login or not password:
            messagebox.showerror("Ошибка", "Введите логин и пароль!")
            return
        
        try:
            with open('data/users.json', 'r', encoding='utf-8') as file:
                users_data = json.load(file)
        except FileNotFoundError:
            messagebox.showerror("Ошибка", "Файл users.json не найден!")
            return
        except json.JSONDecodeError:
            messagebox.showerror("Ошибка", "Файл users.json поврежден!")
            return
        
        user_found = None
        for user in users_data:
            if user.get('login') == login and user.get('password') == password:
                user_found = user
                break
        
        if user_found:
            try:
                user_obj = User(
                    name=user_found.get('name', ''),
                    age=user_found.get('age', ''),
                    city=user_found.get('city', ''),
                    phone=user_found.get('phone', ''),
                    email=user_found.get('email', '')
                )
                self.root.destroy()
                new_root = tk.Tk()
                UserWindow(new_root, user_obj, self.restart_app)
                new_root.mainloop()
            except ValueError as e:
                messagebox.showerror("Ошибка данных", f"Некорректные данные пользователя:\n{e}")
        else:
            messagebox.showerror("Ошибка", "Неверный логин или пароль!")
    
    def restart_app(self):
        #self.root.destroy()
        new_root = tk.Tk()
        AuthWindow(new_root)
        new_root.mainloop()