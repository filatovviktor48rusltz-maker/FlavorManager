import customtkinter as ctk

from database import Database
from ui.main_window import MainWindow

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")

db = Database()

app = MainWindow()

app.mainloop()

db.close()