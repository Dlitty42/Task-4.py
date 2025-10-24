import sys
from PySide6.QtWidgets import (
    QApplication,
    QWidget,
    QLineEdit,
    QPushButton,
    QLabel,
    QVBoxLayout,
    QHBoxLayout
)


class Calculator(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Calculator")

        # --- Inputs ---
        self.num1_input = QLineEdit()
        self.num1_input.setPlaceholderText("Enter first number")

        self.num2_input = QLineEdit()
        self.num2_input.setPlaceholderText("Enter second number")

        # --- Result label ---
        self.result_label = QLabel("Result will appear here")

        # --- Buttons ---
        self.add_btn = QPushButton("Add")
        self.sub_btn = QPushButton("Subtract")
        self.mul_btn = QPushButton("Multiply")
        self.div_btn = QPushButton("Divide")

        # connect signals -> slots (functions)
        self.add_btn.clicked.connect(self.add_numbers)
        self.sub_btn.clicked.connect(self.subtract_numbers)
        self.mul_btn.clicked.connect(self.multiply_numbers)
        self.div_btn.clicked.connect(self.divide_numbers)

        # --- Layout ---
        main_layout = QVBoxLayout()

        # put inputs in layout
        main_layout.addWidget(self.num1_input)
        main_layout.addWidget(self.num2_input)

        # row of buttons
        btn_row = QHBoxLayout()
        btn_row.addWidget(self.add_btn)
        btn_row.addWidget(self.sub_btn)
        btn_row.addWidget(self.mul_btn)
        btn_row.addWidget(self.div_btn)

        main_layout.addLayout(btn_row)

        # result at the bottom
        main_layout.addWidget(self.result_label)

        self.setLayout(main_layout)

    # --- Helper to safely get numbers ---
    def get_inputs(self):
        try:
            a = float(self.num1_input.text())
            b = float(self.num2_input.text())
            return a, b, ""
        except ValueError:
            return None, None, "Error: please enter valid numbers."

    # --- Operations ---
    def add_numbers(self):
        a, b, err = self.get_inputs()
        if err:
            self.result_label.setText(err)
        else:
            self.result_label.setText(f"Result: {a + b}")

    def subtract_numbers(self):
        a, b, err = self.get_inputs()
        if err:
            self.result_label.setText(err)
        else:
            self.result_label.setText(f"Result: {a - b}")

    def multiply_numbers(self):
        a, b, err = self.get_inputs()
        if err:
            self.result_label.setText(err)
        else:
            self.result_label.setText(f"Result: {a * b}")

    def divide_numbers(self):
        a, b, err = self.get_inputs()
        if err:
            self.result_label.setText(err)
        else:
            if b == 0:
                self.result_label.setText("Error: cannot divide by zero.")
            else:
                self.result_label.setText(f"Result: {a / b}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Calculator()
    window.show()
    sys.exit(app.exec())
