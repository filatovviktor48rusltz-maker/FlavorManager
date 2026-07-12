import customtkinter as ctk


class TabDialog(ctk.CTkToplevel):

    def __init__(self, parent, name=""):

        super().__init__(parent)

        self.title("Новая вкладка")
        self.geometry("430x300")
        self.resizable(False, False)

        self.grab_set()

        self.result = None

        ctk.CTkLabel(
            self,
            text="Название вкладки",
            font=("Arial",18,"bold")
        ).pack(pady=(20,5))

        self.entry = ctk.CTkEntry(
            self,
            width=320
        )

        self.entry.pack()

        self.entry.insert(0, name)

        self.entry.focus()

        self.entry.select_range(0, "end")


        buttons = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        buttons.pack(pady=25)

        ctk.CTkButton(
            buttons,
            text="Отмена",
            width=120,
            fg_color="gray40",
            command=self.destroy
        ).pack(side="left", padx=5)

        ctk.CTkButton(
            buttons,
            text="Создать",
            width=120,
            command=self.save
        ).pack(side="left", padx=5)

    # =====================================

    def save(self):

        name = self.entry.get().strip()

        if name == "":
            return

        self.result = name

        self.destroy()