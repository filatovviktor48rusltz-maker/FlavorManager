import customtkinter as ctk

from base_history_repository import BaseHistoryRepository
from base_repository import BaseRepository
from tkinter import messagebox
from base_inventory_service import BaseInventoryService


class BaseHistoryPanel:

    def __init__(self, parent, ingredients_tab):

        self.parent = parent

        self.ingredients_tab = ingredients_tab

        self.repository = BaseHistoryRepository()

        self.ingredient_repository = BaseRepository()

        self.selected_history_id = None

        self.inventory = BaseInventoryService()

        self.selected_card = None

        self.cards = {}

        # ---------- Заголовок ----------

        title = ctk.CTkLabel(
            parent,
            text="История",
            font=("Arial", 22, "bold")
        )

        title.pack(pady=15)

        # ---------- Кнопки ----------

        buttons = ctk.CTkFrame(
            parent,
            fg_color="transparent"
        )

        buttons.pack(fill="x", padx=10)

        self.undo_button = ctk.CTkButton(
            buttons,
            text="↶ Отменить действие",
            command=self.undo_action
        )

        self.undo_button.pack(fill="x", pady=(0, 5))

        self.redo_button = ctk.CTkButton(
            buttons,
            text="↷ Вернуть обратно",
            command=self.redo_action
        )

        self.redo_button.pack(fill="x")

        # ---------- История ----------

        self.history_frame = ctk.CTkScrollableFrame(parent)

        self.history_frame.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.load_history()

    # ====================================================

    def load_history(self):

        for widget in self.history_frame.winfo_children():
            widget.destroy()

        history = self.repository.get_all()

        for history_id, recipe_name, multiplier, created_at, is_undone in history:

            card = ctk.CTkFrame(
                self.history_frame,
                corner_radius=10
            )

            top = ctk.CTkFrame(
                card,
                fg_color="transparent"
            )

            top.pack(
                fill="x",
                padx=12,
                pady=(10, 5)
            )

            self.cards[history_id] = card

            if is_undone:

                card.configure(
                    fg_color="#4b4b4b"
                )

            card.pack(
                fill="x",
                pady=5
            )


            card.bind(
                "<Button-1>",
                lambda e, hid=history_id: self.select_history(hid)
            )

            date = ctk.CTkLabel(
                top,
                text=created_at,
                font=("Arial", 12)
            )

            date.pack(
                side="left"
            )

            ctk.CTkButton(
                top,
                text="✕",
                width=28,
                height=28,
                fg_color="firebrick",
                hover_color="darkred",
                command=lambda hid=history_id: self.delete_history(hid)
            ).pack(
                side="right"
            )

            if is_undone:

                status = ctk.CTkLabel(
                    card,
                    text="❌ ОТМЕНЕНО",
                    text_color="tomato",
                    font=("Arial", 13, "bold")
                )

                status.pack(anchor="w", padx=10)

            recipe = ctk.CTkLabel(
                card,
                text=recipe_name,
                font=("Arial", 16, "bold")
            )

            recipe.pack(anchor="w", padx=10)

            mode = ctk.CTkLabel(
                card,
                text=f"{multiplier} котёл"
                if multiplier == 1
                else f"{multiplier} котла"
            )

            mode.pack(anchor="w", padx=10, pady=(0, 5))

            items = self.repository.get_items(history_id)

            for ingredient_name, amount in items:

                line = ctk.CTkLabel(
                    card,
                    text=f"• {ingredient_name}   -{amount:.2f} кг"
                )

                line.pack(anchor="w", padx=22, pady=1)

        

    # ====================================================

    def select_history(self, history_id):

        if self.selected_card is not None:
            self.selected_card.configure(
                border_width=0
            )

        self.selected_history_id = history_id

        self.selected_card = self.cards[history_id]

        self.selected_card.configure(
            border_width=2,
            border_color="#3B82F6"
        )

    # ====================================================

    def undo_action(self):

        if self.selected_history_id is None:

            messagebox.showwarning(
                "Внимание",
                "Выберите запись истории."
            )

            return

        if self.repository.is_undone(self.selected_history_id):

            messagebox.showinfo(
                "Информация",
                "Это действие уже отменено."
            )

            return

        items = self.repository.get_history_items(
            self.selected_history_id
        )

        for ingredient_id, ingredient_name, amount in items:

            self.inventory.add_ingredient(
                ingredient_id,
                amount
            )

        self.repository.mark_undone(
            self.selected_history_id
        )

        self.ingredients_tab.refresh()

        self.refresh()

    # ====================================================

    def redo_action(self):

        if self.selected_history_id is None:

            messagebox.showwarning(
                "Внимание",
                "Выберите запись истории."
            )

            return

        if not self.repository.is_undone(
            self.selected_history_id
        ):

            messagebox.showinfo(
                "Информация",
                "Это действие не было отменено."
            )

            return

        items = self.repository.get_history_items(
            self.selected_history_id
        )

        for ingredient_id, ingredient_name, amount in items:

            current = self.ingredient_repository.get_weight(
                ingredient_id
            )

            if current < amount:

                messagebox.showerror(
                    "Недостаточно ингредиента",
                    f'"{ingredient_name}" осталось {current} кг, требуется {amount} кг.'
                )

                return

        for ingredient_id, ingredient_name, amount in items:

            self.inventory.remove_ingredient(
                ingredient_id,
                amount
            )

        self.repository.unmark_undone(
            self.selected_history_id
        )

        self.ingredients_tab.refresh()

        self.refresh()

    # ====================================================

    def refresh(self):

        self.selected_history_id = None
        self.selected_card = None

        self.load_history()

    def delete_history(self, history_id):

        answer = messagebox.askyesno(
            "Удаление",
            "Удалить запись из истории?"
        )

        if not answer:
            return

        self.repository.delete_history(
            history_id
        )

        self.refresh()

        # ====================================================

    def delete_history(self, history_id):

        answer = messagebox.askyesno(
            "Удаление",
            "Удалить запись из истории?"
        )

        if not answer:
            return

        self.repository.delete_history(
            history_id
        )

        if self.selected_history_id == history_id:
            self.selected_history_id = None
            self.selected_card = None

        self.refresh()
