import customtkinter as ctk
from tkinter import ttk
from ui.tab_dialog import TabDialog
from ui.select_recipe_dialog import SelectRecipeDialog
from recipe_repository import RecipeRepository
from flavor_repository import FlavorRepository
from recipe_tabs_repository import RecipeTabsRepository
from tkinter import messagebox
from tkinter import filedialog
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime


class RecipesTab:

    def __init__(self, parent):

        self.parent = parent

        self.tabs = {}
        self.current_tab = None
        self.tabs_repository = RecipeTabsRepository()
        self.recipe_repository = RecipeRepository()
        self.flavor_repository = FlavorRepository()

        # ---------------- Заголовок ----------------

        title = ctk.CTkLabel(
            parent,
            text="Рецепты",
            font=("Arial", 24, "bold")
        )

        title.pack(pady=(10, 5))

        # ---------------- Панель вкладок ----------------

        self.tabs_bar = ctk.CTkFrame(
            parent,
            height=45
        )

        self.tabs_bar.pack(
            fill="x",
            padx=10
        )

        # Кнопка создания вкладки

        self.add_tab_button = ctk.CTkButton(
            self.tabs_bar,
            text="+",
            width=40,
            command=self.create_tab
        )

        self.add_tab_button.pack(
            side="right",
            padx=5,
            pady=5
        )

        # ---------------- Рабочая область ----------------

        self.workspace = ctk.CTkFrame(parent)

        self.workspace.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.load_tabs()

    def create_tab(self):

        dialog = TabDialog(self.parent)

        dialog.wait_window()

        if dialog.result is None:
            return

        name = dialog.result
        tab_id = self.tabs_repository.add_tab(name)

        if name in self.tabs:
            return

        button = ctk.CTkButton(
            self.tabs_bar,
            text=name,
            width=120,
            command=lambda n=name: self.open_tab(n)
        )

        button.pack(
            side="left",
            padx=4,
            pady=5
        )

        frame = ctk.CTkFrame(
            self.workspace
        )

        self.tabs[name] = {
            "id": tab_id,
            "button": button,
            "frame": frame
        }

        self.open_tab(name)

        

    def open_tab(self, name):

        if self.current_tab:

            self.tabs[self.current_tab]["frame"].pack_forget()

            self.tabs[self.current_tab]["button"].configure(
                fg_color=("gray75", "gray30")
            )

        self.current_tab = name

        self.tabs[name]["button"].configure(
            fg_color="#2563EB"
        )

        frame = self.tabs[name]["frame"]

        frame.pack(
            fill="both",
            expand=True
        )

        if not hasattr(frame, "cards"):
            self.create_empty_page(frame)

        for widget in frame.cards.winfo_children():
            widget.destroy()

        self.create_empty_page(frame)

        tab_id = self.tabs[name]["id"]

        recipes = self.tabs_repository.get_recipes(tab_id)

        for recipe_id, recipe_name in recipes:

            self.create_recipe_card(
                frame,
                recipe_id,
                recipe_name
            )

        if not hasattr(frame, "initialized"):

            frame.initialized = True

            self.create_empty_page(frame)

    def create_empty_page(self, frame):

        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=1)

        frame.cards = ctk.CTkScrollableFrame(frame)

        frame.cards.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=10,
            pady=(10, 5)
        )

        bottom = ctk.CTkFrame(
            frame,
            fg_color="transparent"
        )

        bottom.grid(
            row=1,
            column=0,
            sticky="ew",
            padx=10,
            pady=(0, 10)
        )

        ctk.CTkButton(
            bottom,
            text="Экспорт в Excel",
            command=self.export_excel
        ).pack(
            side="left",
            padx=(0,10)
        )

        ctk.CTkButton(
            bottom,
            text="+ Добавить рецепт",
            command=lambda: self.add_recipe(frame)
        ).pack(
            side="right"
        )

    def add_recipe(self, frame):

        dialog = SelectRecipeDialog(self.parent)

        dialog.wait_window()

        if dialog.result is None:
            return

        recipe_id, recipe_name = dialog.result

        tab_id = self.tabs[self.current_tab]["id"]

        self.tabs_repository.add_recipe_to_tab(
            tab_id,
            recipe_id
        )

        self.create_recipe_card(
            frame,
            recipe_id,
            recipe_name
        )

    from tkinter import ttk

    def create_recipe_card(self, frame, recipe_id, recipe_name):

        card = ctk.CTkFrame(
            frame.cards,
            corner_radius=12,
            border_width=5,
            border_color="#404040"
        )

        card.pack(
            fill="x",
            padx=15,
            pady=10
        )

        # ---------------- Верх карточки ----------------

        top = ctk.CTkFrame(
            card,
            fg_color="transparent"
        )

        top.pack(
            fill="x",
            padx=10,
            pady=(10,5)
        )

        ctk.CTkLabel(
            top,
            text=recipe_name,
            font=("Arial",18,"bold")
        ).pack(side="left")

        

        ctk.CTkButton(
            top,
            text="🗑",
            width=35,
            fg_color="firebrick",
            command=lambda: self.remove_recipe(
                recipe_id,
                card
            )
        ).pack(
            side="right",
            padx=2
        )

        table = ctk.CTkFrame(card)

        table.pack(
            fill="x",
            padx=10,
            pady=(0,10)
        )

        header = ctk.CTkFrame(table)

        header.pack(fill="x")

        headers = [
            ("Ароматизатор", 320),
            ("На 1", 180),
            ("На 4", 180),
            ("Остаток", 190),
            ("Котлов", 190),
            ("Пастеризаций", 220)
        ]

        for text, width in headers:

            ctk.CTkLabel(
                header,
                text=text,
                width=width,
                font=("Arial",14,"bold")
            ).pack(
                side="left",
                padx=2,
                pady=4
            )

        items = self.recipe_repository.get_recipe_items(recipe_id)

        # ---------------- Таблица ----------------

        items = self.recipe_repository.get_recipe_items(recipe_id)
        table_height = max(1, len(items))

        for flavor_id, flavor_name, amount in items:

            stock = self.flavor_repository.get_weight(flavor_id)

            kettles = int(stock // amount)

            pasteurizations = kettles // 4

            row = ctk.CTkFrame(table)

            row.pack(
                fill="x",
                pady=1
            )

            values = [
                (flavor_name,320),
                (f"{amount:.2f}",180),
                (f"{amount*4:.2f}",180),
                (f"{stock:.2f}",190),
                (str(kettles),190),
                (str(pasteurizations),220)
            ]

            for value,width in values:

                ctk.CTkLabel(
                    row,
                    text=value,
                    width=width
                ).pack(
                    side="left",
                    padx=2,
                    pady=3
                )

    def load_tabs(self):

        tabs = self.tabs_repository.get_all_tabs()

        for tab_id, name in tabs:

            tab = ctk.CTkFrame(
                self.tabs_bar,
                fg_color="transparent"
            )

            button = ctk.CTkButton(
                tab,
                text=name,
                width=120,
                command=lambda n=name: self.open_tab(n)
            )

            button.pack(
                side="left"
            )

            edit_btn = ctk.CTkButton(
                tab,
                text="✏",
                width=30,
                fg_color="#3B82F6",
                hover_color="#2563EB",
                command=lambda n=name: self.rename_tab(n)
            )

            edit_btn.pack(
                side="left",
                padx=(2, 0)
            )

            delete_btn = ctk.CTkButton(
                tab,
                text="✕",
                width=30,
                fg_color="firebrick",
                hover_color="darkred",
                command=lambda n=name: self.delete_tab(n)
            )

            delete_btn.pack(
                side="left",
                padx=(2, 0)
            )

            tab.pack(
                side="left",
                padx=4,
                pady=5
            )

            frame = ctk.CTkFrame(
                self.workspace
            )

            self.tabs[name] = {
                "id": tab_id,
                "tab": tab,
                "button": button,
                "edit": edit_btn,
                "delete": delete_btn,
                "frame": frame
            }

        if tabs:

            self.open_tab(tabs[0][1])


    def remove_recipe(self, recipe_id, card):

        answer = messagebox.askyesno(
            "Удаление",
            "Удалить рецепт из этой вкладки?"
        )

        if not answer:
            return

        tab_id = self.tabs[
            self.current_tab
        ]["id"]

        self.tabs_repository.remove_recipe_from_tab(
            tab_id,
            recipe_id
        )

        card.destroy()
    
    def refresh(self):

        if self.current_tab is None:
            return

        frame = self.tabs[self.current_tab]["frame"]

        for widget in frame.winfo_children():
            widget.destroy()

        self.create_empty_page(frame)

        tab_id = self.tabs[self.current_tab]["id"]

        recipes = self.tabs_repository.get_recipes(tab_id)

        for recipe_id, recipe_name in recipes:

            self.create_recipe_card(
                frame,
                recipe_id,
                recipe_name
            )
    def rename_tab(self, name):

        dialog = TabDialog(
            self.parent,
            name
        )

        dialog.wait_window()

        if dialog.result is None:
            return

        new_name = dialog.result

        if new_name == name:
            return

        if new_name in self.tabs:
            messagebox.showerror(
                "Ошибка",
                "Такая вкладка уже существует."
            )
            return

        tab = self.tabs.pop(name)

        tab["button"].configure(
            text=new_name,
            command=lambda n=new_name: self.open_tab(n)
        )

        tab["edit"].configure(
            command=lambda n=new_name: self.rename_tab(n)
        )

        tab["delete"].configure(
            command=lambda n=new_name: self.delete_tab(n)
        )

        self.tabs[new_name] = tab

        if self.current_tab == name:
            self.current_tab = new_name

        self.tabs_repository.rename_tab(
            tab["id"],
            new_name
        )

    def delete_tab(self, name):

        answer = messagebox.askyesno(
            "Удаление",
            f'Удалить вкладку "{name}"?'
        )

        if not answer:
            return

        tab = self.tabs[name]

        self.tabs_repository.delete_tab(
            tab["id"]
        )

        tab["frame"].destroy()

        tab["tab"].destroy()

        del self.tabs[name]

        if self.current_tab == name:

            self.current_tab = None

            if self.tabs:

                first = next(iter(self.tabs))

                self.open_tab(first)

    def add_tab_widget(self, tab_id, name):

        tab = ctk.CTkFrame(
            self.tabs_bar,
            fg_color="transparent"
        )

        tab.pack(
            side="left",
            padx=4,
            pady=5
        )

        button = ctk.CTkButton(
            tab,
            text=name,
            width=120,
            command=lambda n=name: self.open_tab(n)
        )

        button.pack(side="left")

        edit_btn = ctk.CTkButton(
            tab,
            text="✏",
            width=30,
            fg_color="#3B82F6",
            hover_color="#2563EB",
            command=lambda n=name: self.rename_tab(n)
        )

        edit_btn.pack(side="left", padx=(2, 0))

        delete_btn = ctk.CTkButton(
            tab,
            text="✕",
            width=30,
            fg_color="firebrick",
            hover_color="darkred",
            command=lambda n=name: self.delete_tab(n)
        )

        delete_btn.pack(side="left", padx=(2, 0))

        frame = ctk.CTkFrame(self.workspace)

        self.tabs[name] = {
            "id": tab_id,
            "tab": tab,
            "button": button,
            "edit": edit_btn,
            "delete": delete_btn,
            "frame": frame
        }

    def export_excel(self):

        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[("Excel", "*.xlsx")],
            initialfile=f"aroms_recipes_{datetime.now().strftime('%Y-%m-%d')}.xlsx"
        )

        if not filename:
            return

        wb = Workbook()

        # удаляем стандартный лист
        wb.remove(wb.active)

        tabs = self.tabs_repository.get_all_tabs()

        for tab_id, tab_name in tabs:

            ws = wb.create_sheet(title=tab_name[:31])

            headers = [
                "Рецепт",
                "Ароматизатор",
                "На 1 котёл",
                "На 4 котла",
                "Остаток",
                "Хватит котлов",
                "Хватит пастеризаций"
            ]

            for col, text in enumerate(headers, start=1):

                cell = ws.cell(row=1, column=col)

                cell.value = text

                cell.font = Font(bold=True)

                cell.fill = PatternFill(
                    fill_type="solid",
                    fgColor="DDDDDD"
                )

                cell.alignment = Alignment(horizontal="center")

            row = 2

            recipes = self.tabs_repository.get_recipes(tab_id)

            for recipe_id, recipe_name in recipes:

                items = self.recipe_repository.get_recipe_items(recipe_id)

                first = True

                for flavor_id, flavor_name, amount in items:

                    stock = self.flavor_repository.get_weight(flavor_id)

                    kettles = int(stock // amount) if amount else 0

                    pasteurizations = kettles // 4

                    if first:
                        ws.cell(row=row, column=1).value = recipe_name
                        first = False

                    ws.cell(row=row, column=2).value = flavor_name
                    ws.cell(row=row, column=3).value = amount
                    ws.cell(row=row, column=4).value = amount * 4
                    ws.cell(row=row, column=5).value = stock
                    ws.cell(row=row, column=6).value = kettles
                    ws.cell(row=row, column=7).value = pasteurizations

                    row += 1

                row += 1

            widths = {
                "A": 28,
                "B": 28,
                "C": 14,
                "D": 14,
                "E": 14,
                "F": 18,
                "G": 22
            }

            for col, width in widths.items():
                ws.column_dimensions[col].width = width

        wb.save(filename)
