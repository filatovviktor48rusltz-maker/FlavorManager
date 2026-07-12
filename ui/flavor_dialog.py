import customtkinter as ctk
from tkinter import messagebox


class FlavorDialog(ctk.CTkToplevel):

    def __init__(
        self,
        parent,
        title,
        name="",
        weight=""
    ):

        super().__init__(parent)


        self.title(title)

        self.geometry(
            "350x250"
        )


        self.result = None


        self.grab_set()


        ctk.CTkLabel(
            self,
            text="Название"
        ).pack(
            pady=10
        )


        self.name_entry = ctk.CTkEntry(
            self
        )

        self.name_entry.pack(
            padx=20,
            fill="x"
        )

        self.name_entry.insert(
            0,
            name
        )


        ctk.CTkLabel(
            self,
            text="Количество (кг)"
        ).pack(
            pady=10
        )


        self.weight_entry = ctk.CTkEntry(
            self
        )

        self.weight_entry.pack(
            padx=20,
            fill="x"
        )

        self.weight_entry.insert(
            0,
            str(weight)
        )


        ctk.CTkButton(
            self,
            text="Сохранить",
            command=self.save
        ).pack(
            pady=20
        )


    def save(self):

        name = self.name_entry.get().strip()

        if name == "":

            messagebox.showerror(
                "Ошибка",
                "Введите название ароматизатора."
            )

            return

        text = self.weight_entry.get().replace(",", ".").strip()

        try:

            weight = float(text)

        except ValueError:

            messagebox.showerror(
                "Ошибка",
                "Количество должно быть числом."
            )

            return

        if weight < 0:

            messagebox.showerror(
                "Ошибка",
                "Количество не может быть отрицательным."
            )

            return

        self.result = (
            name,
            weight
        )

        self.destroy()