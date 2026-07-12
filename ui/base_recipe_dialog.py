import customtkinter as ctk
from tkinter import messagebox

from base_repository import BaseRepository
from base_recipe_repository import BaseRecipeRepository


class BaseRecipeDialog(ctk.CTkToplevel):

    def __init__(self, parent, recipe_id=None, on_save=None):
        super().__init__(parent)

        self.recipe_id = recipe_id
        self.on_save = on_save

        self.title("Новая основа" if recipe_id is None else "Редактирование основы")
        self.geometry("700x600")
        self.grab_set()

        self.ingredient_repository = BaseRepository()
        self.recipe_repository = BaseRecipeRepository()

        self.ingredients = self.ingredient_repository.get_all_for_recipe()

        ctk.CTkLabel(self, text="Название основы",
                     font=("Arial", 18, "bold")).pack(pady=(20, 5))

        self.recipe_name = ctk.CTkEntry(self)
        self.recipe_name.pack(fill="x", padx=20)

        ctk.CTkLabel(self, text="Ингредиенты",
                     font=("Arial", 16)).pack(pady=15)

        self.items_frame = ctk.CTkScrollableFrame(self)
        self.items_frame.pack(fill="both", expand=True, padx=20)

        self.rows = []
        self.add_row()

        ctk.CTkButton(
            self,
            text="+ Добавить ингредиент",
            command=self.add_row
        ).pack(pady=10)

        ctk.CTkButton(
            self,
            text="Сохранить",
            command=self.save_recipe
        ).pack(pady=15)

        if self.recipe_id is not None:
            self.load_recipe()

    def add_row(self):
        row = ctk.CTkFrame(self.items_frame)
        row.pack(fill="x", pady=5)

        names = [name for _, name in self.ingredients]

        combo = ctk.CTkComboBox(row, values=names, width=300)
        if names:
            combo.set(names[0])
        combo.pack(side="left", fill="x", expand=True, padx=5)

        amount = ctk.CTkEntry(row, width=120, placeholder_text="кг")
        amount.pack(side="left", padx=5)

        ctk.CTkButton(
            row,
            text="✕",
            width=35,
            fg_color="firebrick",
            command=lambda r=row: self.remove_row(r)
        ).pack(side="left", padx=5)

        self.rows.append((combo, amount))

    def remove_row(self, row):
        if len(self.rows) == 1:
            return

        for item in self.rows:
            if item[0].master == row:
                self.rows.remove(item)
                break

        row.destroy()

    def save_recipe(self):
        recipe_name = self.recipe_name.get().strip()

        if not recipe_name:
            messagebox.showerror("Ошибка", "Введите название основы.")
            return

        recipe_items = []
        used = set()

        for combo, amount_entry in self.rows:
            ingredient_name = combo.get().strip()

            if not ingredient_name:
                continue

            if ingredient_name in used:
                messagebox.showerror("Ошибка", f'Ингредиент "{ingredient_name}" уже добавлен.')
                return

            used.add(ingredient_name)

            text = amount_entry.get().replace(",", ".").strip()

            if not text:
                messagebox.showerror("Ошибка", f'Введите количество для "{ingredient_name}".')
                return

            try:
                amount = float(text)
            except ValueError:
                messagebox.showerror("Ошибка", f'Количество "{ingredient_name}" должно быть числом.')
                return

            if amount <= 0:
                messagebox.showerror("Ошибка", "Количество должно быть больше нуля.")
                return

            ingredient_id = self.ingredient_repository.get_id_by_name(ingredient_name)
            recipe_items.append((ingredient_id, amount))

        if not recipe_items:
            messagebox.showerror("Ошибка", "Добавьте хотя бы один ингредиент.")
            return

        if self.recipe_id is None:
            recipe_id = self.recipe_repository.add_recipe(recipe_name)
        else:
            recipe_id = self.recipe_id
            self.recipe_repository.update_recipe(recipe_id, recipe_name)
            self.recipe_repository.delete_recipe_items(recipe_id)

        for ingredient_id, amount in recipe_items:
            self.recipe_repository.add_item(recipe_id, ingredient_id, amount)

        messagebox.showinfo("Готово", "Основа успешно сохранена.")

        if self.on_save:
            self.on_save()

        self.destroy()

    def load_recipe(self):
        recipe = self.recipe_repository.get_recipe(self.recipe_id)
        if recipe is None:
            return

        self.recipe_name.delete(0, "end")
        self.recipe_name.insert(0, recipe[1])

        for widget in self.items_frame.winfo_children():
            widget.destroy()

        self.rows.clear()

        for ingredient_id, ingredient_name, amount in self.recipe_repository.get_recipe_items(self.recipe_id):
            self.add_row()
            combo, entry = self.rows[-1]
            combo.set(ingredient_name)
            entry.insert(0, str(amount))
