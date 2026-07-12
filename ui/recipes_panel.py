import customtkinter as ctk
from ui.recipe_dialog import RecipeDialog
from recipe_repository import RecipeRepository
from flavor_repository import FlavorRepository
from tkinter import messagebox
from history_repository import HistoryRepository
from datetime import datetime
from inventory_service import InventoryService



class RecipesPanel:

    def __init__(self, parent, flavors_tab, history_panel):
        self.parent = parent
        self.flavors_tab = flavors_tab
        self.history_panel = history_panel
        
        self.repository = RecipeRepository()
        self.flavor_repository = FlavorRepository()
        self.history_repository = HistoryRepository()
        self.inventory = InventoryService()

        title = ctk.CTkLabel(
            parent,
            text="Рецепты",
            font=("Arial", 22, "bold")
        )

        title.pack(pady=15)

        self.recipes_frame = ctk.CTkScrollableFrame(parent)

        self.recipes_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=(10, 5)
        )

            

        # ---------------- Панель кнопок ----------------

        buttons = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        buttons.pack(
            fill="x",
            padx=10,
            pady=(0, 10),
            side="bottom"
        )

        # Добавить рецепт
        ctk.CTkButton(
            buttons,
            text="Добавить рецепт",
            command=self.add_recipe
        ).pack(fill="x", pady=4)


        self.load_recipes()

   # =========================================

    def add_recipe(self):

        dialog = RecipeDialog(
            self.parent,
            on_save=self.refresh_all
        )

        dialog.wait_window()

    def load_recipes(self):

        for widget in self.recipes_frame.winfo_children():
            widget.destroy()

        recipes = self.repository.get_all()

        for recipe_id, recipe_name in recipes:

            card = ctk.CTkFrame(self.recipes_frame)

            card.pack(
                fill="x",
                padx=5,
                pady=4
            )

            row = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            row.pack(
                fill="x",
                padx=8,
                pady=8
            )

            label = ctk.CTkLabel(
                row,
                text=recipe_name,
                font=("Arial", 15, "bold"),
                anchor="w"
            )

            label.pack(
                side="left",
                expand=True,
                fill="x"
            )

            ctk.CTkButton(
                row,
                text="1",
                width=36,
                command=lambda rid=recipe_id: self.make_recipe(rid, 1)
            ).pack(side="left", padx=2)

            ctk.CTkButton(
                row,
                text="4",
                width=36,
                command=lambda rid=recipe_id: self.make_recipe(rid, 4)
            ).pack(side="left", padx=2)

            ctk.CTkButton(
                row,
                text="✏",
                width=36,
                fg_color="#3B82F6",
                hover_color="#2563EB",
                command=lambda rid=recipe_id: self.edit_recipe(rid)
            ).pack(side="left", padx=(10,2))

            ctk.CTkButton(
                row,
                text="🗑",
                width=36,
                fg_color="firebrick",
                hover_color="darkred",
                command=lambda rid=recipe_id: self.delete_recipe(rid)
            ).pack(side="left", padx=2)

    def make_recipe(self, recipe_id, multiplier):

        recipe = self.repository.get_recipe_items(recipe_id)

        for flavor_id, flavor_name, amount in recipe:

            current = self.flavor_repository.get_weight(flavor_id)

            need = amount * multiplier

            if current < need:

                from tkinter import messagebox

                messagebox.showerror(
                    "Недостаточно ароматизатора",
                    f'"{flavor_name}" осталось {current} кг, требуется {need} кг.'
                )

                return
            

        # Если все проверки прошли — списываем

        for flavor_id, flavor_name, amount in recipe:

            need = amount * multiplier

            self.inventory.remove_flavor(
                flavor_id,
                need
            )

        recipe_info = self.repository.get_recipe(recipe_id)

        history_id = self.history_repository.add_history(
            recipe_id=recipe_id,
            recipe_name=recipe_info[1],
            multiplier=multiplier,
            created_at=datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        )

        for flavor_id, flavor_name, amount in recipe:

            self.history_repository.add_item(
                history_id,
                flavor_id,
                flavor_name,
                amount * multiplier
            )

        self.flavors_tab.load_flavors()
        self.history_panel.refresh()


    def edit_recipe(self, recipe_id):

        dialog = RecipeDialog(
            self.parent,
            recipe_id=recipe_id,
            on_save=self.refresh_all
        )

        dialog.wait_window()


    def delete_recipe(self, recipe_id):

        recipe = self.repository.get_recipe(recipe_id)

        if recipe is None:
            return

        answer = messagebox.askyesno(
            "Удаление",
            f'Удалить рецепт "{recipe[1]}"?'
        )

        if not answer:
            return

        self.repository.delete_recipe(recipe_id)

        self.refresh_all()

    def refresh_all(self):

        self.load_recipes()
        self.history_panel.refresh()