import customtkinter as ctk
from tkinter import ttk

from flavor_repository import FlavorRepository
from ui.flavor_dialog import FlavorDialog

from ui.recipes_panel import RecipesPanel
from ui.history_panel import HistoryPanel

from tkinter import filedialog
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from datetime import datetime



class FlavorsTab:


    def __init__(self, parent, recipes_tab):

        self.repository = FlavorRepository()
        self.recipes_tab = recipes_tab


        parent.grid_rowconfigure(
            0,
            weight=1
        )

        parent.grid_columnconfigure(
            (0,1,2),
            weight=1
        )


        self.left = ctk.CTkFrame(parent)

        self.left.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=8,
            pady=8
        )


        self.middle = ctk.CTkFrame(parent)

        self.middle.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=8,
            pady=8
        )


        self.right = ctk.CTkFrame(parent)

        self.right.grid(
            row=0,
            column=2,
            sticky="nsew",
            padx=8,
            pady=8
        )

        self.create_flavors_panel()

        self.history_panel = HistoryPanel(
            self.right,
            self
        )

        self.recipes_panel = RecipesPanel(
            self.middle,
            self,
            self.history_panel
        )



    # =====================================================

    def create_flavors_panel(self):



        ctk.CTkLabel(
            self.left,
            text="Ароматизаторы",
            font=("Arial",22,"bold")
        ).pack(
            pady=15
        )


        # ---------- поиск ----------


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
            lambda e:self.load_flavors()
        )


        # ---------- таблица ----------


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


        self.table.heading(
            "id",
            text="ID"
        )

        self.table.heading(
            "name",
            text="Название"
        )


        self.table.heading(
            "weight",
            text="Остаток кг"
        )


        self.table.column(
            "id",
            width=0
        )

        self.table.column(
            "name",
            width=220
        )

        self.table.column(
            "weight",
            width=100,
            anchor="center"
        )


        self.table.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )


        # скрываем ID

        self.table.column(
            "id",
            stretch=False
        )


        # двойное нажатие

        self.table.bind(
            "<Double-1>",
            self.edit_flavor
        )


        # ---------- кнопки ----------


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
            command=self.add_flavor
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
            command=self.delete_flavor
        ).pack(
            side="left",
            expand=True,
            padx=5
        )


        self.load_flavors()
        self.recipes_tab.refresh()



    # =====================================================

    def load_flavors(self):


        for row in self.table.get_children():

            self.table.delete(row)



        search = self.search.get().lower()



        flavors = self.repository.get_all()



        for flavor in flavors:


            id_ = flavor[0]

            name = flavor[1]

            weight = flavor[2]


            if search not in name.lower():

                continue



            tag = ""


            if weight < 10:

                tag="danger"


            elif weight < 20:

                tag="warning"

            
            elif weight >= 20:

                tag="normal"



            self.table.insert(
                "",
                "end",
                values=(
                    id_,
                    name,
                    weight
                ),
                tags=(tag,)
            )



        self.table.tag_configure(
            "danger",
            background="#ffcccc"
        )


        self.table.tag_configure(
            "warning",
            background="#fff2cc"
        )

        self.table.tag_configure(
            "normal",
            background="#8aeca3"
        )



    # =====================================================

    def add_flavor(self):


        dialog = FlavorDialog(
            self.left,
            "Добавить ароматизатор"
        )


        dialog.wait_window()



        if dialog.result:


            name,weight = dialog.result


            self.repository.add(
                name,
                weight
            )


            self.load_flavors()
            self.recipes_tab.refresh()



    # =====================================================

    def edit_flavor(self,event):


        selected = self.table.selection()


        if not selected:

            return



        values = self.table.item(
            selected[0]
        )["values"]



        dialog = FlavorDialog(
            self.left,
            "Редактировать",
            values[1],
            values[2]
        )


        dialog.wait_window()



        if dialog.result:


            name,weight = dialog.result



            self.repository.update(
                values[0],
                name,
                weight
            )


            self.load_flavors()
            self.recipes_tab.refresh()



    # =====================================================

    def delete_flavor(self):


        selected = self.table.selection()


        if not selected:

            return



        values = self.table.item(
            selected[0]
        )["values"]



        self.repository.delete(
            values[0]
        )


        self.load_flavors()
        self.recipes_tab.refresh()

    def export_excel(self):

        filename = filedialog.asksaveasfilename(
            defaultextension=".xlsx",
            filetypes=[
                ("Excel", "*.xlsx")
            ],
            initialfile=f"aroms_{datetime.now().strftime('%Y-%m-%d')}.xlsx"
        )

        if not filename:
            return

        wb = Workbook()

        ws = wb.active

        ws.title = "Ароматизаторы"

        headers = [
            "Название ароматизатора",
            "Остаток (кг)",
        ]

        for col, text in enumerate(headers, start=1):

            cell = ws.cell(row=1, column=col)

            cell.value = text

            cell.font = Font(bold=True)

            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="DDDDDD"
            )

            cell.alignment = Alignment(
                horizontal="center"
            )

        row = 2

        flavors = self.repository.get_all()

        # Сортировка по остатку (от меньшего к большему)
        flavors.sort(key=lambda x: x[2])

        for flavor in flavors:

            name = flavor[1]
            weight = flavor[2]

            ws.cell(row=row, column=1).value = name
            ws.cell(row=row, column=2).value = weight

            row += 1

        ws.column_dimensions["A"].width = 35
        ws.column_dimensions["B"].width = 18

        wb.save(filename)