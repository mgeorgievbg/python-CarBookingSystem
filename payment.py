import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QComboBox, QPushButton, QFormLayout, QMessageBox, QLabel, QHBoxLayout
)
from pymongo import MongoClient


class PaymentWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Car Booking Payment (MongoDB)")
        self.resize(600, 420)

        # Connect to MongoDB
        self.init_db()

        layout = QVBoxLayout()
        form_layout = QFormLayout()
        self.form_layout = form_layout

        # Booking selector
        self.booking_id = QComboBox()
        self.load_bookings()
        form_layout.addRow("Booking:", self.booking_id)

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

        # Labels
        self.lbl_card_number = QLabel("Card Number:")
        self.lbl_card_holder = QLabel("Card Holder:")
        self.lbl_expiry_date = QLabel("Expiry Date:")
        self.lbl_ecc_code = QLabel("ECC Code:")

        # Add to form but hide initially
        form_layout.addRow(self.lbl_card_number, self.card_number)
        form_layout.addRow(self.lbl_card_holder, self.card_holder)
        form_layout.addRow(self.lbl_expiry_date, self.expiry_date)
        form_layout.addRow(self.lbl_ecc_code, self.ecc_code)
        self.toggle_card_fields()

        # Buttons
        self.pay_button = QPushButton("Submit Payment")
        self.pay_button.clicked.connect(self.process_payment)

        self.clear_button = QPushButton("Clear")
        self.clear_button.clicked.connect(self.clear_fields)

        self.exit_button = QPushButton("Exit")
        self.exit_button.clicked.connect(self.close)

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.pay_button)
        button_layout.addWidget(self.clear_button)
        button_layout.addWidget(self.exit_button)

        layout.addLayout(form_layout)
        layout.addLayout(button_layout)
        self.setLayout(layout)

    def init_db(self):
        """Connect to MongoDB and initialize collections"""
        try:
            self.client = MongoClient("mongodb://localhost:27017/")
            self.db = self.client["ci"]
            self.bookings = self.db["bookings"]
            self.payments = self.db["payments"]
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Could not connect to MongoDB: {e}")

    def load_bookings(self):
        """Load available bookings from MongoDB"""
        try:
            self.booking_id.clear()
            for booking in self.bookings.find():
                display = f"{booking['_id']} - {booking['customer_name']} ({booking['car_type']})"
                self.booking_id.addItem(display, booking["_id"])
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load bookings: {e}")

    def toggle_card_fields(self):
        """Show or hide credit card fields"""
        is_card = self.method.currentText() == "Credit Card"
        for widget in [
            self.card_number, self.card_holder, self.expiry_date, self.ecc_code,
            self.lbl_card_number, self.lbl_card_holder, self.lbl_expiry_date, self.lbl_ecc_code
        ]:
            widget.setVisible(is_card)

    def clear_fields(self):
        """Reset all input fields"""
        self.amount.clear()
        self.method.setCurrentIndex(0)
        self.card_number.clear()
        self.card_holder.clear()
        self.expiry_date.clear()
        self.ecc_code.clear()
        self.toggle_card_fields()

    def process_payment(self):
        """Insert payment into MongoDB"""
        try:
            booking_id = self.booking_id.currentData()
            amount_text = self.amount.text().strip()
            method = self.method.currentText()

            # Validation
            if not amount_text or not amount_text.replace('.', '', 1).isdigit():
                QMessageBox.warning(self, "Invalid Input", "Enter a valid amount!")
                return

            amount = float(amount_text)

            # Build payment document
            payment = {
                "booking_id": booking_id,
                "amount": amount,
                "method": method,
            }

            # Include card details if applicable
            if method == "Credit Card":
                payment.update({
                    "card_number": self.card_number.text().strip(),
                    "card_holder": self.card_holder.text().strip(),
                    "expiry_date": self.expiry_date.text().strip(),
                    "ecc_code": self.ecc_code.text().strip(),
                })

            # Insert payment record
            self.payments.insert_one(payment)

            QMessageBox.information(
                self,
                "Payment Successful",
                f"✅ Payment saved!\n\nBooking ID: {booking_id}\nAmount: £{amount:.2f}\nMethod: {method}"
            )

            self.clear_fields()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Error saving payment: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PaymentWidget()
    window.show()
    sys.exit(app.exec())
