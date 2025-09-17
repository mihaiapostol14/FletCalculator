
import math
import flet as ft


class CalculatorApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.expression = ""

        # Theme
        self.page.title = "NOVA Calculator"
        self.page.window.icon = "../assets/icon/calculator.ico"
        self.page.theme_mode = ft.ThemeMode.DARK
        self.page.bgcolor = "#080D12"
        self.page.padding = 20

        self.page.window.width = 370
        self.page.window.height = 650
        self.page.window.min_width = 340
        self.page.window.min_height = 580
        self.page.window.resizable = True

        self.GREEN = "#B7F34A"
        self.BG = "#080D12"
        self.SURFACE = "#111A22"
        self.NUMBER = "#1B2731"
        self.OPERATOR = "#263B31"
        self.MUTED = "#84939F"

        # Header
        self.header = ft.Row(
            [
                ft.Column(
                    [
                        ft.Text(
                            "NOVA",
                            size=23,
                            weight=ft.FontWeight.BOLD,
                            color=self.GREEN,
                        ),
                        ft.Text(
                            "SMART CALCULATOR",
                            size=10,
                            color=self.MUTED,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                    spacing=2,
                ),
                ft.Container(
                    content=ft.Icon(
                        ft.Icons.CALCULATE_OUTLINED,
                        color=self.GREEN,
                        size=25,
                    ),
                    bgcolor=self.SURFACE,
                    padding=12,
                    border_radius=14,
                ),
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        )

        # Display
        self.display = ft.TextField(
            value="0",
            read_only=True,
            text_align=ft.TextAlign.RIGHT,
            text_size=34,
            color="#F4F7FA",
            bgcolor=self.SURFACE,
            border_color="transparent",
            focused_border_color=self.GREEN,
            border_radius=18,
            height=100,
            content_padding=20,
            cursor_color=self.GREEN,
        )

        self.expression_label = ft.Text(
            "READY TO CALCULATE",
            size=10,
            color=self.MUTED,
            weight=ft.FontWeight.BOLD,
        )

        # Keyboard
        self.page.on_keyboard_event = self.keyboard_input

        self.page.add(
            ft.Container(
                content=ft.Column(
                    [
                        self.header,
                        ft.Container(height=8),
                        self.expression_label,
                        self.display,
                        ft.Container(height=4),
                        self.create_buttons(),
                        ft.Container(
                            content=ft.Text(
                                "NOVA  •  PRECISION IN EVERY DETAIL",
                                size=9,
                                color="#586874",
                                weight=ft.FontWeight.BOLD,
                            ),
                            alignment=ft.alignment.Alignment.CENTER,
                            padding=8,
                        ),
                    ],
                    spacing=12,
                    expand=True,
                ),
                expand=True,
                padding=5,
            )
        )

    def create_buttons(self):
        buttons = [
            ["C", "⌫", "00", "%"],
            ["÷", "7", "8", "9"],
            ["×", "4", "5", "6"],
            ["−", "1", "2", "3"],
            ["＋", ".", "0", "="],
        ]

        rows = []

        for row in buttons:
            controls = []

            for value in row:
                if value == "=":
                    bgcolor = self.GREEN
                    color = "#101810"
                elif value == "C":
                    bgcolor = "#48282B"
                    color = "#FF777D"
                elif value in ("⌫", "00", "%"):
                    bgcolor = self.SURFACE
                    color = self.GREEN
                elif value in ("＋", "−", "×", "÷"):
                    bgcolor = self.OPERATOR
                    color = self.GREEN
                else:
                    bgcolor = self.NUMBER
                    color = "#F3F6F8"

                controls.append(
                    ft.Container(
                        content=ft.TextButton(
                            content=ft.Text(
                                value,
                                size=21,
                                weight=ft.FontWeight.BOLD,
                                color=color,
                            ),
                            on_click=lambda e, v=value:
                                self.button_click(v),
                            style=ft.ButtonStyle(
                                shape=ft.RoundedRectangleBorder(
                                    radius=16
                                ),
                                overlay_color="#263B31",
                                padding=0,
                            ),
                        ),
                        bgcolor=bgcolor,
                        border_radius=16,
                        expand=True,
                        height=65,
                    )
                )

            rows.append(
                ft.Row(
                    controls,
                    spacing=9,
                    expand=True,
                )
            )

        return ft.Container(
            content=ft.Column(
                rows,
                spacing=9,
                expand=True,
            ),
            bgcolor="#0D151D",
            padding=12,
            border_radius=22,
            expand=True,
        )

    def percent(self):
        try:
            if not self.expression:
                return

            last_number = self.expression

            for op in "+-*/":
                last_number = last_number.split(op)[-1]

            if not last_number:
                return

            value = float(last_number)
            result = value / 100

            formatted_result = (
                str(int(result)) if result.is_integer() else str(result)
            )

            self.expression = (
                self.expression[:-len(last_number)] + formatted_result
            )

        except (ValueError, TypeError, OverflowError):
            self.expression = "Error"

        self.update_display()

    def update_display(self):
        self.display.value = self.expression or "0"
        self.expression_label.value = (
            "CALCULATING..."
            if self.expression
            else "READY TO CALCULATE"
        )
        self.page.update()

    # ==================================================
    # NEW METHOD: Convert mathematical symbols
    # into Python calculation operators
    # ==================================================
    def replace_operator_symbol(self, value):
        symbols = {
            "＋": "+",
            "−": "-",
            "×": "*",
            "÷": "/",
        }

        return symbols.get(value, value)

    def button_click(self, value):

        # NEW CALL: Convert symbols before processing
        value = self.replace_operator_symbol(value)

        if self.expression == "Error":
            self.expression = ""

        if value == "C":
            self.expression = ""

        elif value == "⌫":
            self.expression = self.expression[:-1]

        elif value == "00":
            self.expression += "00"

        elif value == "%":
            self.percent()

        elif value == "=":
            if self.expression:
                self.calculate()
            return

        elif value in "+-*/":
            if self.expression:
                if self.expression[-1] in "+-*/":
                    self.expression = self.expression[:-1]
                self.expression += value

        elif value == ".":
            last_number = self.expression

            for op in "+-*/":
                last_number = last_number.split(op)[-1]

            if "." not in last_number:
                if (
                    not self.expression
                    or self.expression[-1] in "+-*/"
                ):
                    self.expression += "0."
                else:
                    self.expression += "."

        else:
            if self.expression == "0":
                self.expression = value
            else:
                self.expression += value

        self.update_display()

    def calculate(self):
        try:
            expr = self.expression.rstrip("+-*/")

            if not expr:
                return

            self.expression = str(eval(expr))

        except Exception:
            self.expression = "Error"

        self.update_display()

    def keyboard_input(self, e: ft.KeyboardEvent):
        key = e.key

        if self.handle_keyboard(key):
            return

        if self.handle_numpad_numbers(key):
            return

        self.handle_numpad_operators(key)

    def handle_keyboard(self, key: str) -> bool:
        if key.isdigit():
            self.button_click(key)
            return True

        keyboard = {
            "+": "+",
            "-": "-",
            "*": "*",
            "/": "/",
            "%": "%",
            ".": ".",
            "=": "=",
            "Enter": "=",
            "Backspace": "⌫",
            "Delete": "C",
            "Escape": "C",
        }

        if key in keyboard:
            self.button_click(keyboard[key])
            return True

        return False

    def handle_numpad_numbers(self, key: str) -> bool:
        if key.startswith("Numpad") and key[-1].isdigit():
            self.button_click(key[-1])
            return True

        return False

    def handle_numpad_operators(self, key: str):
        operators = {
            "Numpad Add": "+",
            "Numpad Subtract": "-",
            "Numpad Multiply": "*",
            "Numpad Divide": "/",
            "Numpad Decimal": ".",
            "Numpad Enter": "=",
        }

        if key in operators:
            self.button_click(operators[key])


def main(page: ft.Page):
    CalculatorApp(page)


ft.app(target=main)
