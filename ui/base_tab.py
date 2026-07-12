import customtkinter as ctk
from tkinter import ttk

from base_repository import BaseRepository
from ui.base_dialog import BaseDialog
from ui.base_recipes_panel import BaseRecipesPanel
from ui.base_history_panel import BaseHistoryPanel
from openpyxl import Workbook
from tkinter import filedialog
from datetime import datetime


class BaseTab:

    def __init__(self, parent):

        self.repository = BaseRepository()

        parent.grid_rowconfigure(0, weight=1)
        parent.grid_columnconfigure((0, 1, 2), weight=1)

        # ---------- Левая колонка ----------

        self.left = ctk.CTkFrame(parent)

        self.left.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=8,
            pady=8
        )

        # ---------- Средняя ----------

        self.middle = ctk.CTkFrame(parent)

        self.middle.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=8,
            pady=8
        )

        # ---------- Правая ----------

        self.right = ctk.CTkFrame(parent)

        self.right.grid(
            row=0,
            column=2,
            sticky="nsew",
            padx=8,
            pady=8
        )

        self.create_ingredients_panel()
        self.history_panel = BaseHistoryPanel(
            self.right,
            self
        )

        self.recipes_panel = BaseRecipesPanel(
            parent=self.middle,
            ingredients_tab=self,
            history_panel=self.history_panel
        )

    # =====================================================

    def create_ingredients_panel(self):

        ctk.CTkLabel(
            self.left,
            text="Ингредиенты",
            font=("Arial", 22, "bold")
        ).pack(pady=15)

        self.search = ctk.CTkEntry(
            self.left,
            placeholder_text="Поиск..."
        )

        self.search.pack(
            fill="x",
            padx=10
        )

        self.search.bind(
            "<KeyRelease>",
            lambda e: self.load_ingredients()
        )

        columns = (
            "id",
            "name",
            "weight"
        )

        self.table = ttk.Treeview(
            self.left,
            columns=columns,
            show="headings"
        )

        self.table.heading("id", text="ID")
        self.table.heading("name", text="Название")
        self.table.heading("weight", text="Остаток кг")

        self.table.column("id", width=0, stretch=False)
        self.table.column("name", width=220)
        self.table.column("weight", width=100, anchor="center")

        self.table.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.table.bind(
            "<Double-1>",
            self.edit_ingredient
        )

        buttons = ctk.CTkFrame(
            self.left,
            fg_color="transparent"
        )

        buttons.pack(
            fill="x",
            padx=10,
            pady=10
        )

        ctk.CTkButton(
            buttons,
            text="Добавить",
            command=self.add_ingredient
        ).pack(
            side="left",
            expand=True,
            padx=5
        )

        ctk.CTkButton(
            buttons,
            text="Экспорт в Excel",
            command=self.export_excel
        ).pack(
            side="left",
            expand=True,
            padx=5
        )

        ctk.CTkButton(
            buttons,
            text="Удалить",
            fg_color="firebrick",
            command=self.delete_ingredient
        ).pack(
            side="left",
            expand=True,
            padx=5
        )

        self.load_ingredients()

    # =====================================================

    

    # =====================================================

    

    # =====================================================

    def load_ingredients(self):

        for row in self.table.get_children():
            self.table.delete(row)

        search = self.search.get().lower()

        for ingredient in self.repository.get_all():

            if search not in ingredient[1].lower():
                continue

            self.table.insert(
                "",
                "end",
                values=ingredient
            )

    def refresh(self):

        self.load_ingredients()

    # =====================================================

    def add_ingredient(self):

        dialog = BaseDialog(
            self.left,
            "Добавить ингредиент"
        )

        dialog.wait_window()

        if dialog.result:

            name, weight = dialog.result

            self.repository.add(
                name,
                weight
            )

            self.load_ingredients()

    # =====================================================

    def edit_ingredient(self, event):

        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(
            selected[0]
        )["values"]

        dialog = BaseDialog(
            self.left,
            "Редактировать",
            values[1],
            values[2]
        )

        dialog.wait_window()

        if dialog.result:

            name, weight = dialog.result

            self.repository.update(
                values[0],
                name,
                weight
            )

            self.load_ingredients()

    # =====================================================

    def delete_ingredient(self):

        selected = self.table.selection()

        if not selected:
            return

        values = self.table.item(
            selected[0]
        )["values"]

        self.repository.delete(values[0])

        self.load_ingredients()

    def export_excel(self):

        workbook = Workbook()

        sheet = workbook.active

        sheet.title = "Ингредиенты"

        sheet["A1"] = "Название ингредиента"
        sheet["B1"] = "Количество (кг)"

        ingredients = self.repository.get_all()

        row = 2

        for ingredient_id, name, weight in ingredients:

            sheet.cell(row=row, column=1).value = name
            sheet.cell(row=row, column=2).value = weight

            row += 1

        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            initialfile=f"ingredients_{datetime.now().strftime('%Y-%m-%d')}.xlsx",
            filetypes=[
                ("Excel", "*.xlsx")
            ]
        )

        if filename:

            workbook.save(filename)