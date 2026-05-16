#!/usr/bin/env python3
"""
Калькулятор на PyQt6 для Windows.
Базовые операции: +, -, ×, ÷
"""

import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QGridLayout,
    QPushButton, QLineEdit
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class Calculator(QWidget):
    """Простой калькулятор с минималистичным интерфейсом."""

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Калькулятор")
        self.setFixedSize(280, 380)

        # Состояние
        self.current = "0"
        self.first = None
        self.operation = None
        self.reset_next = False

        self._setup_ui()

    def _setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(8)

        # Дисплей
        self.display = QLineEdit("0")
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        font = QFont("Segoe UI", 24)
        self.display.setFont(font)
        self.display.setFixedHeight(60)
        self.display.setStyleSheet(
            "QLineEdit { border: 1px solid #ccc; border-radius: 6px; "
            "padding: 4px 10px; background: #f9f9f9; }"
        )
        layout.addWidget(self.display)

        # Кнопки
        grid = QGridLayout()
        grid.setSpacing(6)

        buttons = [
            ("C", 0, 0), ("÷", 0, 1), ("×", 0, 2), ("⌫", 0, 3),
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("−", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("+", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("=", 3, 3),
            ("0", 4, 0), (".", 4, 1),
        ]

        for text, row, col in buttons:
            btn = QPushButton(text)
            btn.setFixedSize(56, 48)
            btn.setFont(QFont("Segoe UI", 14))

            # Стили
            if text in ("C", "⌫"):
                btn.setStyleSheet(
                    "QPushButton { background: #e57373; color: white; "
                    "border: none; border-radius: 6px; }"
                    "QPushButton:hover { background: #ef5350; }"
                    "QPushButton:pressed { background: #d32f2f; }"
                )
            elif text in ("+", "−", "×", "÷", "="):
                btn.setStyleSheet(
                    "QPushButton { background: #64b5f6; color: white; "
                    "border: none; border-radius: 6px; }"
                    "QPushButton:hover { background: #42a5f5; }"
                    "QPushButton:pressed { background: #1e88e5; }"
                )
            else:
                btn.setStyleSheet(
                    "QPushButton { background: #e0e0e0; border: none; "
                    "border-radius: 6px; }"
                    "QPushButton:hover { background: #bdbdbd; }"
                    "QPushButton:pressed { background: #9e9e9e; }"
                )

            # Кнопка 0 на две колонки
            if text == "0":
                grid.addWidget(btn, row, col, 1, 2)
            else:
                grid.addWidget(btn, row, col)

            btn.clicked.connect(self._make_handler(text))

        layout.addLayout(grid)
        self.setLayout(layout)

    def _make_handler(self, text):
        def handler():
            self._on_button(text)
        return handler

    def _on_button(self, text):
        if text.isdigit() or text == ".":
            self._on_digit(text)
        elif text in ("+", "−", "×", "÷"):
            self._on_operator(text)
        elif text == "=":
            self._on_equal()
        elif text == "C":
            self._on_clear()
        elif text == "⌫":
            self._on_backspace()

    def _on_digit(self, char):
        if self.reset_next:
            self.current = "0"
            self.reset_next = False
        if char == ".":
            if "." not in self.current:
                self.current += "."
        else:
            if self.current == "0":
                self.current = char
            else:
                self.current += char
        self._update_display()

    def _on_operator(self, op):
        self.first = float(self.current)
        self.operation = op
        self.reset_next = True

    def _on_equal(self):
        if self.first is None or self.operation is None:
            return
        second = float(self.current)
        maps = {
            "+": lambda a, b: a + b,
            "−": lambda a, b: a - b,
            "×": lambda a, b: a * b,
            "÷": lambda a, b: a / b if b != 0 else float("inf"),
        }
        result = maps[self.operation](self.first, second)
        if result == float("inf"):
            self.current = "Ошибка"
        else:
            self.current = str(round(result, 10)).rstrip("0").rstrip(".")
        self.first = None
        self.operation = None
        self.reset_next = True
        self._update_display()

    def _on_clear(self):
        self.current = "0"
        self.first = None
        self.operation = None
        self.reset_next = False
        self._update_display()

    def _on_backspace(self):
        if self.reset_next:
            return
        if len(self.current) > 1:
            self.current = self.current[:-1]
        else:
            self.current = "0"
        self._update_display()

    def _update_display(self):
        self.display.setText(self.current)


def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = Calculator()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
