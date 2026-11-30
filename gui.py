"""Abaculus: graphical calculator (Tkinter).

Run with:  python gui.py
You can click the buttons or type on the keyboard.
Enter = calculate, Escape = clear.
"""

import tkinter as tk

from calculator import calculate, CalculatorError
from main import format_result

# Each inner list is one row of buttons: (label, text to insert / action).
# Labels that are actions ("C", "<-", "=") are handled in on_button().
BUTTON_ROWS = [
    [("C", "C"), ("⌫", "BACK"), ("(", "("), (")", ")")],
    [("7", "7"), ("8", "8"), ("9", "9"), ("÷", "/")],
    [("4", "4"), ("5", "5"), ("6", "6"), ("×", "*")],
    [("1", "1"), ("2", "2"), ("3", "3"), ("−", "-")],
    [("0", "0"), (".", "."), ("^", "**"), ("+", "+")],
    [("%", "%"), ("=", "=")],
]

OPERATOR_LABELS = {"÷", "×", "−", "+", "^", "%"}


class AbaculusApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Abaculus")
        self.resizable(False, False)

        self.text = tk.StringVar()
        # Clear any old error message as soon as the display changes.
        self.text.trace_add("write", lambda *_: self.error.set(""))
        self.error = tk.StringVar()

        self._build_display()
        self._build_buttons()
        self._bind_keys()

        self.entry.focus_set()

    # ----- building the window -----

    def _build_display(self):
        self.entry = tk.Entry(
            self,
            textvariable=self.text,
            font=("TkDefaultFont", 22),
            justify="right",
            bd=0,
            relief="flat",
        )
        self.entry.grid(row=0, column=0, columnspan=4, sticky="nsew",
                        padx=10, pady=(12, 2), ipady=8)

        tk.Label(
            self,
            textvariable=self.error,
            fg="#c0392b",
            anchor="e",
            font=("TkDefaultFont", 10),
        ).grid(row=1, column=0, columnspan=4, sticky="ew", padx=10)

    def _build_buttons(self):
        for row_number, row in enumerate(BUTTON_ROWS, start=2):
            for col_number, (label, value) in enumerate(row):
                # The "=" button is wide: it fills the rest of its row.
                span = 3 if label == "=" else 1
                button = tk.Button(
                    self,
                    text=label,
                    font=("TkDefaultFont", 14),
                    width=4,
                    height=2,
                    takefocus=0,  # keep keyboard focus in the display
                    command=lambda v=value: self.on_button(v),
                )
                button.grid(row=row_number, column=col_number,
                            columnspan=span, sticky="nsew", padx=3, pady=3)

        for column in range(4):
            self.columnconfigure(column, weight=1)
        self.rowconfigure(len(BUTTON_ROWS) + 2, minsize=8)  # bottom padding

    def _bind_keys(self):
        self.bind("<Return>", lambda event: self.evaluate())
        self.bind("<KP_Enter>", lambda event: self.evaluate())
        self.bind("<Escape>", lambda event: self.clear())

    # ----- what the buttons do -----

    def on_button(self, value):
        if value == "C":
            self.clear()
        elif value == "BACK":
            self.text.set(self.text.get()[:-1])
        elif value == "=":
            self.evaluate()
        else:
            self.text.set(self.text.get() + value)
        self.entry.icursor(tk.END)
        self.entry.focus_set()

    def clear(self):
        self.text.set("")

    def evaluate(self):
        expression = self.text.get()
        if not expression.strip():
            return
        try:
            result = format_result(calculate(expression))
        except CalculatorError as error:
            # Keep what the user typed so they can fix it.
            self.error.set(f"Error: {error}")
            return
        self.text.set(result)
        self.entry.icursor(tk.END)


def main():
    AbaculusApp().mainloop()


if __name__ == "__main__":
    main()
