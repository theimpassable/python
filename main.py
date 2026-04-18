import tkinter as tk
from windows.auth_window import AuthWindow

def main():
    root = tk.Tk()
    AuthWindow(root)
    root.mainloop()

if __name__ == "__main__":
    main()