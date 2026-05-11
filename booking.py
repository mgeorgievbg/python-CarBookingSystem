import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QComboBox, QDateTimeEdit, QPushButton, QFormLayout, QMessageBox
)
from PyQt6.QtCore import QDateTime
from pymongo import MongoClient


class CarBookingWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Car Booking System (MongoDB)")
        self.resize(600, 420)

        # Initialize MongoDB connection
        self.init_db()

        layout = QVBoxLayout()

        # Form layout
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

        # Car location
        self.car_location = QComboBox()
        self.car_location.addItems([
            "London", "Luton", "Cambridge", "Oxford", "Birmingham",
            "Manchester", "Leeds", "Newcastle", "Edinburgh", "Glasgow"
        ])
        form_layout.addRow("Car Location:", self.car_location)

        layout.addLayout(form_layout)

        # Buttons
        self.book_button = QPushButton("Book Now")
        self.cancel_button = QPushButton("Cancel")

        self.book_button.clicked.connect(self.book_car)
        self.cancel_button.clicked.connect(self.close)

        layout.addWidget(self.book_button)
        layout.addWidget(self.cancel_button)

        self.setLayout(layout)

    def init_db(self):
        """Connect to MongoDB and set up bookings collection"""
        try:
            # Connect to local MongoDB instance
            self.client = MongoClient("mongodb://localhost:27017/")
            self.db = self.client["ci"]  # same database name as login/registration
            self.bookings = self.db["bookings"]

        except Exception as e:
            QMessageBox.critical(self, "MongoDB Error", f"Could not connect to MongoDB: {e}")

    def book_car(self):
        """Insert booking into MongoDB"""
        name = self.customer_name.text().strip()
        car = self.car_type.currentText()
        pickup = self.pickup_date.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        return_date = self.return_date.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        car_location = self.car_location.currentText()

        if not name:
            QMessageBox.warning(self, "Missing Info", "Please enter customer name!")
            return

        try:
            booking = {
                "customer_name": name,
                "car_type": car,
                "pickup": pickup,
                "return_date": return_date,
                "car_location": car_location
            }

            self.bookings.insert_one(booking)

            QMessageBox.information(
                self,
                "Booking Confirmed",
                f"✅ Booking saved!\n\nCustomer: {name}\nCar: {car}\nPickup: {pickup}\nReturn: {return_date}\nLocation: {car_location}"
            )

            # Reset form fields
            self.customer_name.clear()
            self.car_type.setCurrentIndex(0)
            self.pickup_date.setDateTime(QDateTime.currentDateTime())
            self.return_date.setDateTime(QDateTime.currentDateTime().addDays(1))
            self.car_location.setCurrentIndex(0)

        except Exception as e:
            QMessageBox.critical(self, "MongoDB Error", f"Error saving booking: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CarBookingWidget()
    window.show()
    sys.exit(app.exec())
