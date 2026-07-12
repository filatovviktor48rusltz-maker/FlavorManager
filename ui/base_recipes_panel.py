import customtkinter as ctk
from tkinter import messagebox
from datetime import datetime

from ui.base_recipe_dialog import BaseRecipeDialog
from base_recipe_repository import BaseRecipeRepository
from base_repository import BaseRepository
from base_history_repository import BaseHistoryRepository
from base_inventory_service import BaseInventoryService


class BaseRecipesPanel:

    def __init__(self, parent, ingredients_tab, history_panel):
        self.parent = parent
        self.ingredients_tab = ingredients_tab
        self.history_panel = history_panel

        self.repository = BaseRecipeRepository()
        self.ingredient_repository = BaseRepository()
        self.history_repository = BaseHistoryRepository()
        self.inventory = BaseInventoryService()

        title = ctk.CTkLabel(
            parent,
            text="Используем",
            font=("Arial", 22, "bold")
        )
        title.pack(pady=15)

        self.recipes_frame = ctk.CTkScrollableFrame(parent)
        self.recipes_frame.pack(fill="both", expand=True, padx=10, pady=(10, 5))

        buttons = ctk.CTkFrame(parent, fg_color="transparent")
        buttons.pack(fill="x", padx=10, pady=(0, 10), side="bottom")

        ctk.CTkButton(
            buttons,
            text="Добавить основу",
            command=self.add_recipe
        ).pack(fill="x", pady=4)

        self.load_recipes()

    def add_recipe(self):
        dialog = BaseRecipeDialog(
            self.parent,
            on_save=self.load_recipes
        )
        dialog.wait_window()

    def load_recipes(self):
        for widget in self.recipes_frame.winfo_children():
            widget.destroy()

        recipes = self.repository.get_all()

        for recipe_id, recipe_name in recipes:

            card = ctk.CTkFrame(
                self.recipes_frame,
                corner_radius=12,
                border_width=1,
                border_color="#404040"
            )
            card.pack(fill="x", padx=5, pady=4)

            row = ctk.CTkFrame(card, fg_color="transparent")
            row.pack(fill="x", padx=8, pady=8)

            ctk.CTkLabel(
                row,
                text=recipe_name,
                font=("Arial", 15, "bold"),
                anchor="w"
            ).pack(side="left", fill="x", expand=True)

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
            ).pack(side="left", padx=(10, 2))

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

        for ingredient_id, ingredient_name, amount in recipe:
            current = self.ingredient_repository.get_weight(ingredient_id)
            need = amount * multiplier

            if current < need:
                messagebox.showerror(
                    "Недостаточно ингредиента",
                    f'"{ingredient_name}" осталось {current} кг, требуется {need} кг.'
                )
                return

        for ingredient_id, ingredient_name, amount in recipe:
            self.inventory.remove_ingredient(
                ingredient_id,
                amount * multiplier
            )

        recipe_info = self.repository.get_recipe(recipe_id)

        history_id = self.history_repository.add_history(
            recipe_id=recipe_id,
            recipe_name=recipe_info[1],
            multiplier=multiplier,
            created_at=datetime.now().strftime("%d.%m.%Y %H:%M:%S")
        )

        for ingredient_id, ingredient_name, amount in recipe:
            self.history_repository.add_item(
                history_id,
                ingredient_id,
                ingredient_name,
                amount * multiplier
            )

        self.refresh_all()

        messagebox.showinfo(
            "Готово",
            "Ингредиенты успешно списаны."
        )

    def edit_recipe(self, recipe_id):
        dialog = BaseRecipeDialog(
            self.parent,
            recipe_id=recipe_id,
            on_save=self.refresh_all
        )
        dialog.wait_window()

    def delete_recipe(self, recipe_id):
        recipe = self.repository.get_recipe(recipe_id)

        if recipe is None:
            return

        if not messagebox.askyesno(
            "Удаление",
            f'Удалить рецепт "{recipe[1]}"?'
        ):
            return

        self.repository.delete_recipe(recipe_id)
        self.refresh_all()

    def refresh_all(self):
        self.ingredients_tab.refresh()
        self.load_recipes()
        self.history_panel.refresh()
