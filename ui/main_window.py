import customtkinter as ctk

from ui.flavors_tab import FlavorsTab
from ui.recipes_tab import RecipesTab
from ui.base_tab import BaseTab


class MainWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Учет ароматизаторов")

        self.geometry("1700x900")

        self.minsize(1400, 800)

        self.tabs = ctk.CTkTabview(self)

        self.tabs.pack(fill="both", expand=True, padx=10, pady=10)

        tab1 = self.tabs.add("Ароматизаторы")
        tab2 = self.tabs.add("Рецепты")
        tab3 = self.tabs.add("Основа")

        self.recipes_tab = RecipesTab(tab2)

        self.flavors_tab = FlavorsTab(
            tab1,
            self.recipes_tab
        )

        BaseTab(tab3)