import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit, QComboBox, QDateTimeEdit,
    QPushButton, QFormLayout, QMessageBox, QLabel, QTabWidget, QHBoxLayout
)
from PyQt6.QtCore import QDateTime
from PyQt6 import QtCore
from pymongo import MongoClient
from bson import ObjectId


class BookingPaymentApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("EV Car Booking & Payment System")
        self.resize(700, 500)

        # Connect to MongoDB
        self.init_db()

        # Tab widget
        self.tabs = QTabWidget()
        self.booking_tab = QWidget()
        self.payment_tab = QWidget()

        # Setup both tabs
        self.setup_booking_tab()
        self.setup_payment_tab()

        # Add tabs to main window
        self.tabs.addTab(self.booking_tab, "Book a Car")
        self.tabs.addTab(self.payment_tab, "Make a Payment")

        # Layout
        layout = QVBoxLayout()
        layout.addWidget(self.tabs)
        self.setLayout(layout)

    def style_button(self, button, color):
        """Reusable styling helper for colored buttons"""
        styles = {
            "green": {
                "bg": "#28a745", "hover": "#218838", "pressed": "#1e7e34", "text": "white"
            },
            "yellow": {
                "bg": "#ffc107", "hover": "#e0a800", "pressed": "#c69500", "text": "black"
            },
            "red": {
                "bg": "#dc3545", "hover": "#c82333", "pressed": "#bd2130", "text": "white"
            }
        }
        c = styles[color]
        button.setFixedSize(160, 45)
        button.setStyleSheet(f"""
            QPushButton {{
                background-color: {c['bg']};
                color: {c['text']};
                border-radius: 8px;
                padding: 8px 16px;
            }}
            QPushButton:hover {{
                background-color: {c['hover']};
            }}
            QPushButton:pressed {{
                background-color: {c['pressed']};
            }}
        """)

    # --------------------- DATABASE --------------------- #
    def init_db(self):
        try:
            self.client = MongoClient("mongodb://localhost:27017/")
            self.db = self.client["ci"]
            self.bookings = self.db["bookings"]
            self.payments = self.db["payments"]
        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Could not connect to MongoDB: {e}")

    # --------------------- BOOKING TAB --------------------- #
    def setup_booking_tab(self):
        layout = QVBoxLayout()
        form_layout = QFormLayout()

        # Customer name
        self.customer_name = QLineEdit()
        form_layout.addRow("Customer Name:", self.customer_name)

        # Car type
        self.car_type = QComboBox()
        self.car_type.addItems(["Nissan EV", "Toyota EV", "Mercedes EV", "BMW EV", "Audi EV"])
        form_layout.addRow("Car Type:", self.car_type)

        # Pickup datetime
        self.pickup_date = QDateTimeEdit(QDateTime.currentDateTime())
        self.pickup_date.setCalendarPopup(True)
        form_layout.addRow("Pickup Date/Time:", self.pickup_date)

        # Return datetime
        self.return_date = QDateTimeEdit(QDateTime.currentDateTime().addDays(1))
        self.return_date.setCalendarPopup(True)
        form_layout.addRow("Return Date/Time:", self.return_date)

        # Location
        self.car_location = QComboBox()
        self.car_location.addItems([
            "London", "Luton", "Cambridge", "Oxford", "Birmingham",
            "Manchester", "Leeds", "Newcastle", "Edinburgh", "Glasgow"
        ])
        form_layout.addRow("Pickup Location:", self.car_location)

        layout.addLayout(form_layout)

        # Buttons
        self.book_button = QPushButton("Confirm Booking")
        self.clear_booking_button = QPushButton("Clear")
        self.logout_button = QPushButton("Logout")

        self.style_button(self.book_button, "green")
        self.style_button(self.clear_booking_button, "yellow")
        self.style_button(self.logout_button, "red")

        self.book_button.clicked.connect(self.book_car)
        self.clear_booking_button.clicked.connect(self.clear_booking_form)
        self.logout_button.clicked.connect(self.close)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.book_button)
        btn_layout.addWidget(self.clear_booking_button)
        btn_layout.addWidget(self.logout_button)
        btn_layout.setSpacing(25)
        btn_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)

        layout.addLayout(btn_layout)

        # ✅ Add this line:
        self.booking_tab.setLayout(layout)

    def clear_booking_form(self):
        self.customer_name.clear()
        self.car_type.setCurrentIndex(0)
        self.pickup_date.setDateTime(QDateTime.currentDateTime())
        self.return_date.setDateTime(QDateTime.currentDateTime().addDays(1))
        self.car_location.setCurrentIndex(0)

    def book_car(self):
        name = self.customer_name.text().strip()
        car = self.car_type.currentText()
        pickup = self.pickup_date.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        return_date = self.return_date.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        location = self.car_location.currentText()

        if not name:
            QMessageBox.warning(self, "Missing Info", "Please enter customer name!")
            return

        booking = {
            "customer_name": name,
            "car_type": car,
            "pickup": pickup,
            "return_date": return_date,
            "car_location": location
        }

        try:
            result = self.bookings.insert_one(booking)
            QMessageBox.information(
                self,
                "Booking Confirmed",
                f"✅ Booking saved!\n\nCustomer: {name}\nCar: {car}\nPickup: {pickup}\nReturn: {return_date}\nLocation: {location}"
            )
            self.clear_booking_form()
            self.load_bookings()
            self.tabs.setCurrentWidget(self.payment_tab)
            self.booking_id.setCurrentText(f"{result.inserted_id} - {name} ({car})")

        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Error saving booking: {e}")

    # --------------------- PAYMENT TAB --------------------- #
    def setup_payment_tab(self):
        layout = QVBoxLayout()
        form_layout = QFormLayout()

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

        # Credit Card Fields
        self.card_number = QLineEdit()
        self.card_holder = QLineEdit()
        self.expiry_date = QLineEdit()
        self.ecc_code = QLineEdit()
        self.card_number.setPlaceholderText("Card Number")
        self.card_holder.setPlaceholderText("Card Holder Name")
        self.expiry_date.setPlaceholderText("MM/YY")
        self.ecc_code.setPlaceholderText("ECC")

        self.lbl_card_number = QLabel("Card Number:")
        self.lbl_card_holder = QLabel("Card Holder:")
        self.lbl_expiry_date = QLabel("Expiry Date:")
        self.lbl_ecc_code = QLabel("ECC Code:")

        for label, field in [
            (self.lbl_card_number, self.card_number),
            (self.lbl_card_holder, self.card_holder),
            (self.lbl_expiry_date, self.expiry_date),
            (self.lbl_ecc_code, self.ecc_code)
        ]:
            form_layout.addRow(label, field)

        self.toggle_card_fields()

        # Buttons
        self.pay_button = QPushButton("Submit Payment")
        self.clear_payment_button = QPushButton("Clear")
        self.logout_payment_button = QPushButton("Logout")

        self.style_button(self.pay_button, "green")     # Submit = green
        self.style_button(self.clear_payment_button, "yellow")  # Clear = yellow
        self.style_button(self.logout_payment_button, "red")     # Logout = red

        self.pay_button.clicked.connect(self.process_payment)
        self.clear_payment_button.clicked.connect(self.clear_payment_form)
        self.logout_payment_button.clicked.connect(self.close)



        layout.addLayout(form_layout)

        btn_layout = QHBoxLayout()
        btn_layout.addWidget(self.pay_button)
        btn_layout.addWidget(self.clear_payment_button)
        btn_layout.addWidget(self.logout_payment_button)
        btn_layout.setSpacing(25)
        btn_layout.setAlignment(QtCore.Qt.AlignmentFlag.AlignCenter)
        layout.addLayout(btn_layout)

        # ✅ Add this line:
        self.payment_tab.setLayout(layout)

    def toggle_card_fields(self):
        is_card = self.method.currentText() == "Credit Card"
        for w in [
            self.lbl_card_number, self.card_number,
            self.lbl_card_holder, self.card_holder,
            self.lbl_expiry_date, self.expiry_date,
            self.lbl_ecc_code, self.ecc_code
        ]:
            w.setVisible(is_card)

    def clear_payment_form(self):
        self.amount.clear()
        self.method.setCurrentIndex(0)
        self.card_number.clear()
        self.card_holder.clear()
        self.expiry_date.clear()
        self.ecc_code.clear()
        self.toggle_card_fields()

    def load_bookings(self):
        """Load all existing bookings"""
        try:
            self.booking_id.clear()
            for b in self.bookings.find():
                display = f"{b['_id']} - {b['customer_name']} ({b['car_type']})"
                self.booking_id.addItem(display, str(b["_id"]))
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Could not load bookings: {e}")

    def process_payment(self):
        """Insert payment record"""
        try:
            booking_id = self.booking_id.currentData()
            amount_text = self.amount.text().strip()
            method = self.method.currentText()

            if not amount_text or not amount_text.replace('.', '', 1).isdigit():
                QMessageBox.warning(self, "Invalid Input", "Enter a valid amount!")
                return

            amount = float(amount_text)
            payment = {
                "booking_id": ObjectId(booking_id),
                "amount": amount,
                "method": method
            }

            if method == "Credit Card":
                payment.update({
                    "card_number": self.card_number.text(),
                    "card_holder": self.card_holder.text(),
                    "expiry_date": self.expiry_date.text(),
                    "ecc_code": self.ecc_code.text(),
                })

            self.payments.insert_one(payment)
            QMessageBox.information(self, "Payment Saved", "✅ Payment recorded successfully!")
            self.clear_payment_form()

        except Exception as e:
            QMessageBox.critical(self, "Database Error", f"Error saving payment: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BookingPaymentApp()
    window.show()
    sys.exit(app.exec())
