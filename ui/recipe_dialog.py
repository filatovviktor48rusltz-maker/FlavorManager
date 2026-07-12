import customtkinter as ctk
from flavor_repository import FlavorRepository
from tkinter import messagebox
from recipe_repository import RecipeRepository


class RecipeDialog(ctk.CTkToplevel):

    def __init__(self, parent, recipe_id=None, on_save=None):

        super().__init__(parent)

        if recipe_id is None:
            self.title("Новый рецепт")
        else:
            self.title("Редактирование рецепта")
        self.geometry("700x600")

        self.grab_set()

        self.result = None

        # Работа с ароматизаторами
        self.flavor_repository = FlavorRepository()

        self.flavors = self.flavor_repository.get_all_for_recipe()

        # Работа с рецептами
        self.recipe_repository = RecipeRepository()

        self.on_save = on_save
        self.recipe_id = recipe_id

        # ------------------------

        ctk.CTkLabel(
            self,
            text="Название рецепта",
            font=("Arial", 18, "bold")
        ).pack(pady=(20, 5))

        self.recipe_name = ctk.CTkEntry(self)

        self.recipe_name.pack(
            fill="x",
            padx=20
        )

        # ------------------------

        ctk.CTkLabel(
            self,
            text="Ароматизаторы",
            font=("Arial", 16)
        ).pack(pady=15)

        self.items_frame = ctk.CTkScrollableFrame(self)

        self.items_frame.pack(
            fill="both",
            expand=True,
            padx=20
        )

        # Пока одна строка

        self.rows = []

        self.add_row()

        # ------------------------

        ctk.CTkButton(
            self,
            text="+ Добавить ароматизатор",
            command=self.add_row
        ).pack(pady=10)

        # ------------------------

        ctk.CTkButton(
            self,
            text="Сохранить",
            command=self.save_recipe
        ).pack(pady=15)

        if self.recipe_id is not None:
            self.load_recipe()

    # ====================================

    def add_row(self):

        row = ctk.CTkFrame(self.items_frame)

        row.pack(
            fill="x",
            pady=5
        )

        flavor_names = [name for _, name in self.flavors]

        name = ctk.CTkComboBox(
            row,
            values=flavor_names,
            width=300
        )

        

        if self.flavors:
            name.set(self.flavors[0][1])

        name.pack(
            side="left",
            fill="x",
            expand=True,
            padx=5
        )

        amount = ctk.CTkEntry(
            row,
            width=120,
            placeholder_text="кг"
        )

        amount.pack(
            side="left",
            padx=5
        )
        delete_btn = ctk.CTkButton(
            row,
            text="✕",
            width=35,
            fg_color="firebrick",
            command=lambda r=row: self.remove_row(r)
        )

        delete_btn.pack(
            side="left",
            padx=5
        )

        self.rows.append(
            (
                name,
                amount
            )
        )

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

        if recipe_name == "":

            messagebox.showerror(
                "Ошибка",
                "Введите название рецепта."
            )

            return


        recipe_items = []


        used = set()


        for combo, amount_entry in self.rows:

            flavor = combo.get()

            if flavor == "":

                continue


            if flavor in used:

                messagebox.showerror(
                    "Ошибка",
                    f'Ароматизатор "{flavor}" уже добавлен.'
                )

                return

            used.add(flavor)

            text = amount_entry.get().replace(",", ".").strip()

            if text == "":

                messagebox.showerror(
                    "Ошибка",
                    f'Введите количество для "{flavor}".'
                )

                return

            try:

                amount = float(text)

            except ValueError:

                messagebox.showerror(
                    "Ошибка",
                    f'Количество "{flavor}" должно быть числом.'
                )

                return

            if amount <= 0:

                messagebox.showerror(
                    "Ошибка",
                    "Количество должно быть больше нуля."
                )

                return

            flavor_id = self.flavor_repository.get_id_by_name(flavor)

            if flavor_id is None:
                messagebox.showerror(
                    "Ошибка",
                    f'Ароматизатор "{flavor}" не найден.'
                )
                return

            recipe_items.append(
                (
                    flavor_id,
                    amount
                )
            )


        if len(recipe_items) == 0:

            messagebox.showerror(
                "Ошибка",
                "Добавьте хотя бы один ароматизатор."
            )

            return


        # ---------- Создание нового рецепта ----------

        if self.recipe_id is None:

            recipe_id = self.recipe_repository.add_recipe(
                recipe_name
            )

        # ---------- Редактирование ----------

        else:

            recipe_id = self.recipe_id

            self.recipe_repository.update_recipe(
                recipe_id,
                recipe_name
            )

            self.recipe_repository.delete_recipe_items(
                recipe_id
            )

        # ---------- Сохраняем состав ----------

        for flavor_id, amount in recipe_items:

            self.recipe_repository.add_item(
                recipe_id,
                flavor_id,
                amount
            )


        messagebox.showinfo(
            "Готово",
            "Рецепт успешно сохранён."
        )

        if self.on_save:
            self.on_save()

        self.destroy()

    def load_recipe(self):

        recipe = self.recipe_repository.get_recipe(self.recipe_id)

        if recipe is None:
            return

        self.recipe_name.delete(0, "end")
        self.recipe_name.insert(0, recipe[1])

        # удаляем пустую строку
        for widget in self.items_frame.winfo_children():
            widget.destroy()

        self.rows.clear()

        items = self.recipe_repository.get_recipe_items(self.recipe_id)

        for flavor_id, flavor_name, amount in items:

            self.add_row()

            combo, entry = self.rows[-1]

            combo.set(flavor_name)

            entry.insert(0, str(amount))

