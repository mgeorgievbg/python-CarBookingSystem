import sys
import mysql.connector
from mysql.connector import Error
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QComboBox, QPushButton, QFormLayout, QMessageBox, QLabel, QHBoxLayout
)


class PaymentWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Car Booking Payment")
        self.resize(600, 420)

        # Connect to DB
        self.init_db()

        layout = QVBoxLayout()
        form_layout = QFormLayout()
        self.form_layout = form_layout  # Save for later use

        # Booking ID (choose from existing bookings)
        self.booking_id = QComboBox()
        self.load_bookings()  # Load booking IDs from DB
        form_layout.addRow("Booking ID:", self.booking_id)

        # Payment Amount
        self.amount = QLineEdit()
        self.amount.setPlaceholderText("Enter amount (e.g. 100.00)")
        form_layout.addRow("Amount:", self.amount)

        # Payment Method
        self.method = QComboBox()
        self.method.addItems(["PayPal", "Credit Card"])
        self.method.currentTextChanged.connect(self.toggle_card_fields)
        form_layout.addRow("Payment Method:", self.method)

        # Credit Card Fields (hidden by default)
        self.card_number = QLineEdit()
        self.card_number.setPlaceholderText("Card Number")
        self.card_holder = QLineEdit()
        self.card_holder.setPlaceholderText("Card Holder Name")
        self.expiry_date = QLineEdit()
        self.expiry_date.setPlaceholderText("MM/YY")
        self.ecc_code = QLineEdit()
        self.ecc_code.setPlaceholderText("ECC Code")

        # Add to form but hide initially
        self.lbl_card_number = QLabel("Card Number:")
        self.lbl_card_holder = QLabel("Card Holder:")
        self.lbl_expiry_date = QLabel("Expiry Date:")
        self.lbl_ecc_code = QLabel("ECC Code:")

        form_layout.addRow(self.lbl_card_number, self.card_number)
        form_layout.addRow(self.lbl_card_holder, self.card_holder)
        form_layout.addRow(self.lbl_expiry_date, self.expiry_date)
        form_layout.addRow(self.lbl_ecc_code, self.ecc_code)
        self.card_number.hide()
        self.card_holder.hide()
        self.expiry_date.hide()
        self.ecc_code.hide()
        self.lbl_card_number.hide()
        self.lbl_card_holder.hide()
        self.lbl_expiry_date.hide()
        self.lbl_ecc_code.hide()

        # Buttons
        self.pay_button = QPushButton("Submit Payment")
        self.pay_button.clicked.connect(self.process_payment)

        self.exit_button = QPushButton("Exit")
        self.exit_button.clicked.connect(self.close)

        self.back_button = QPushButton("Clear")
        self.back_button.clicked.connect(self.clear_fields)

        hor_layout = QHBoxLayout()

        layout.addLayout(form_layout)
        layout.addLayout(hor_layout)
        hor_layout.addWidget(self.pay_button)
        hor_layout.addWidget(self.back_button)
        hor_layout.addWidget(self.exit_button)
        self.setLayout(layout)

    def clear_fields(self):
        self.amount.clear()
        self.method.setCurrentIndex(0)
        self.card_number.clear()
        self.card_holder.clear()
        self.expiry_date.clear()
        self.ecc_code.clear()

    def toggle_card_fields(self):
        is_card = self.method.currentText() == "Credit Card"
        self.card_number.setVisible(is_card)
        self.card_holder.setVisible(is_card)
        self.expiry_date.setVisible(is_card)
        self.ecc_code.setVisible(is_card)
        self.lbl_card_number.setVisible(is_card)
        self.lbl_card_holder.setVisible(is_card)
        self.lbl_expiry_date.setVisible(is_card)
        self.lbl_ecc_code.setVisible(is_card)

    def init_db(self):
        """Connect to MySQL"""
        try:
            self.conn = mysql.connector.connect(
                host="localhost",
                user="root",          # Change for your MySQL setup
                password="Mg@20205151",  # Change for your MySQL setup
                database="ci"
            )
            self.cursor = self.conn.cursor()
        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Could not connect: {e}")

    def load_bookings(self):
        """Load available booking IDs from DB"""
        try:
            self.cursor.execute("SELECT id, customer_name, car_type FROM bookings")
            rows = self.cursor.fetchall()
            for row in rows:
                booking_id, name, car = row
                self.booking_id.addItem(f"{booking_id} - {name} ({car})", booking_id)
        except Error as e:
            QMessageBox.critical(self, "Error", f"Could not load bookings: {e}")

    def process_payment(self):
        """Insert payment into MySQL"""
        try:
            booking_id = self.booking_id.currentData()
            amount_text = self.amount.text().strip()
            method = self.method.currentText()

            # Validation
            if not amount_text or not amount_text.replace('.', '', 1).isdigit():
                QMessageBox.warning(self, "Invalid Input", "Enter a valid amount!")
                return

            amount = float(amount_text)

            sql = """INSERT INTO payments (booking_id, amount, method) VALUES (%s, %s, %s)"""
            self.cursor.execute(sql, (booking_id, amount, method))
            self.conn.commit()

            QMessageBox.information(
                self,
                "Payment Successful",
                f"✅ Payment saved!\n\nBooking ID: {booking_id}\nAmount: {amount:.2f}\nMethod: {method}"
            )

            # Reset
            self.amount.clear()
            self.method.setCurrentIndex(0)

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Error saving payment: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PaymentWidget()
    window.show()
    sys.exit(app.exec())
