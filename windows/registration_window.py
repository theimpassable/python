import json
import tkinter as tk
from tkinter import messagebox, ttk
from utils.validators import validate_user_data, check_login_exists

class RegistrationWindow:
    def __init__(self, root, on_back):
        self.root = root
        self.on_back = on_back
        self.root.title("Регистрация")
        self.root.geometry("400x550")
        self.root.resizable(False, False)
        self.create_widgets()
    
    def create_widgets(self):
        tk.Label(self.root, text="Регистрация", font=("Arial", 14, "bold")).pack(pady=10)
        
        frame = ttk.Frame(self.root, padding="20")
        frame.pack(fill=tk.BOTH, expand=True)
        
        fields = [
            ("Логин:", "login"),
            ("Пароль:", "password"),
            ("Имя:", "name"),
            ("Возраст:", "age"),
            ("Город:", "city"),
            ("Телефон:", "phone"),
            ("Email:", "email")
        ]
        
        self.entries = {}
        
        for i, (label_text, field_name) in enumerate(fields):
            tk.Label(frame, text=label_text, font=("Arial", 10)).grid(
                row=i, column=0, sticky='w', pady=5, padx=5
            )
            
            if field_name == "password":
                entry = tk.Entry(frame, width=30, font=("Arial", 10), show="*")
            else:
                entry = tk.Entry(frame, width=30, font=("Arial", 10))
            
            entry.grid(row=i, column=1, pady=5, padx=5)
            self.entries[field_name] = entry
        
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=20)
        
        btn_register = tk.Button(btn_frame, text="Зарегистрироваться", 
                                 command=self.register, bg="#4CAF50", fg="white",
                                 font=("Arial", 10), width=20)
        btn_register.pack(side=tk.LEFT, padx=5)
        
        btn_back = tk.Button(btn_frame, text="Назад", 
                             command=self.go_back, bg="#f44336", fg="white",
                             font=("Arial", 10), width=10)
        btn_back.pack(side=tk.LEFT, padx=5)
        
        for entry in self.entries.values():
            entry.bind('<Return>', lambda e: self.register())
    
    def go_back(self):
        self.root.destroy()
        self.on_back()
    
    def register(self):
        data = {}
        for field_name, entry in self.entries.items():
            if field_name == "password":
                data[field_name] = entry.get()
            else:
                data[field_name] = entry.get().strip()
        
        errors = validate_user_data(data)
        if errors:
            messagebox.showerror("Ошибка валидации", "\n".join(errors))
            return
        
        if check_login_exists(data['login']):
            messagebox.showerror("Ошибка", "Пользователь с таким логином уже существует!")
            return
        
        new_user = {
            "login": data['login'],
            "password": data['password'],
            "name": data['name'],
            "age": data['age'],
            "city": data['city'],
            "phone": data['phone'],
            "email": data['email']
        }
        
        try:
            try:
                with open('data/users.json', 'r', encoding='utf-8') as file:
                    users_data = json.load(file)
            except (FileNotFoundError, json.JSONDecodeError):
                users_data = []
            
            users_data.append(new_user)
            
            with open('data/users.json', 'w', encoding='utf-8') as file:
                json.dump(users_data, file, ensure_ascii=False, indent=4)
            
            messagebox.showinfo("Успех", "Регистрация прошла успешно!")
            self.go_back()
                
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось сохранить данные:\n{e}")