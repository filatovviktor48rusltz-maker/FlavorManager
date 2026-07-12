import customtkinter as ctk

from recipe_repository import RecipeRepository


class SelectRecipeDialog(ctk.CTkToplevel):

    def __init__(self, parent):

        super().__init__(parent)

        self.title("Добавить рецепт")

        self.geometry("500x550")

        self.grab_set()

        self.result = None

        self.repository = RecipeRepository()

        # -------------------------

        ctk.CTkLabel(
            self,
            text="Выберите рецепт",
            font=("Arial", 20, "bold")
        ).pack(pady=(15, 10))

        self.search = ctk.CTkEntry(
            self,
            placeholder_text="Поиск..."
        )

        self.search.pack(
            fill="x",
            padx=15
        )

        self.search.bind(
            "<KeyRelease>",
            lambda e: self.load_recipes()
        )

        # -------------------------

        self.list = ctk.CTkScrollableFrame(self)

        self.list.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=15
        )

        # -------------------------

        buttons = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        buttons.pack(
            pady=(0, 15)
        )

        ctk.CTkButton(
            buttons,
            text="Отмена",
            width=120,
            command=self.destroy
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            buttons,
            text="Добавить",
            width=120,
            command=self.select_recipe
        ).pack(side="left", padx=5)

        self.selected_recipe = None

        self.load_recipes()

    # ===================================

    def load_recipes(self):

        for widget in self.list.winfo_children():
            widget.destroy()

        search = self.search.get().lower()

        recipes = self.repository.get_all()

        for recipe_id, recipe_name in recipes:

            if search not in recipe_name.lower():
                continue

            btn = ctk.CTkButton(
                self.list,
                text=recipe_name,
                anchor="w",
                command=lambda rid=recipe_id, rn=recipe_name: self.choose(rid, rn)
            )

            btn.pack(
                fill="x",
                pady=3
            )

    # ===================================

    def choose(self, recipe_id, recipe_name):

        self.selected_recipe = (
            recipe_id,
            recipe_name
        )

    # ===================================

    def select_recipe(self):

        if self.selected_recipe is None:
            return

        self.result = self.selected_recipe

        self.destroy()