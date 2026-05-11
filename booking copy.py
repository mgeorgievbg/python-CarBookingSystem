import sys
import mysql.connector
from mysql.connector import Error
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLineEdit,
    QComboBox, QDateTimeEdit, QPushButton, QFormLayout, QMessageBox
)
from PyQt6.QtCore import QDateTime


class CarBookingWidget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Car Booking System")
        self.resize(600, 420)
        

        # Initialize DB
        self.init_db()

        layout = QVBoxLayout()

        # Form layout
        form_layout = QFormLayout()

        # Customer name
        self.customer_name = QLineEdit()
        form_layout.addRow("Customer Name:", self.customer_name)

        # Car type
        self.car_type = QComboBox()
        self.car_type.addItems(["Nisan Ev", "Toyota EV", "Mercedes EV", "BMW EV", "Audi EV"])
        form_layout.addRow("Car Type:", self.car_type)

        # Pickup datetime
        self.pickup_date = QDateTimeEdit(QDateTime.currentDateTime())
        self.pickup_date.setCalendarPopup(True)
        form_layout.addRow("Pickup Date/Time:", self.pickup_date)

        # Return datetime
        self.return_date = QDateTimeEdit(QDateTime.currentDateTime().addDays(1))
        self.return_date.setCalendarPopup(True)
        form_layout.addRow("Return Date/Time:", self.return_date)

        layout.addLayout(form_layout)

        # Car location
        self.car_location = QComboBox()
        self.car_location.addItems(["London", "Luton", "Cambridge", "Oxford", "Birmingham",
                                     "Manchester", "Leeds", "Newcastle", "Edinburgh", "Glasgow"])
        form_layout.addRow("Car Type:", self.car_location)

        # Buttons
        self.book_button = QPushButton("Book Now")
        self.cancel_button = QPushButton("Cancel")

        self.book_button.clicked.connect(self.book_car)
        self.cancel_button.clicked.connect(self.close)

        layout.addWidget(self.book_button)
        layout.addWidget(self.cancel_button)

        self.setLayout(layout)

    def init_db(self):
        """Connect to MySQL and create bookings table if it doesn't exist"""
        try:
            self.conn = mysql.connector.connect(
                host="localhost",      # Change if remote
                user="root",           # Change to your MySQL user
                password="Mg@20205151",   # Change to your MySQL password
                database="ci"  # Make sure this DB exists
            )
            self.cursor = self.conn.cursor()
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS bookings (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    customer_name VARCHAR(100) NOT NULL,
                    car_type VARCHAR(50) NOT NULL,
                    pickup DATETIME NOT NULL,
                    return_date DATETIME NOT NULL,
                    car_location VARCHAR(50) NOT NULL
                )
            """)
            self.conn.commit()
        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Could not connect: {e}")

    def book_car(self):
        """Insert booking into MySQL"""
        name = self.customer_name.text().strip()
        car = self.car_type.currentText()
        pickup = self.pickup_date.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        return_date = self.return_date.dateTime().toString("yyyy-MM-dd hh:mm:ss")
        car_location = self.car_location.currentText()

        if not name:
            QMessageBox.warning(self, "Missing Info", "Please enter customer name!")
            return

        try:
            sql = """INSERT INTO bookings (customer_name, car_type, pickup, return_date, car_location)
                     VALUES (%s, %s, %s, %s, %s)"""
            self.cursor.execute(sql, (name, car, pickup, return_date, car_location))
            self.conn.commit()

            QMessageBox.information(
                self,
                "Booking Confirmed",
                f"✅ Booking saved!\n\nCustomer: {name}\nCar: {car}\nPickup: {pickup}\nReturn: {return_date}\nLocation: {car_location}"
            )

            # Clear form
            self.customer_name.clear()
            self.car_type.setCurrentIndex(0)
            self.pickup_date.setDateTime(QDateTime.currentDateTime())
            self.return_date.setDateTime(QDateTime.currentDateTime().addDays(1))
            self.car_location.setCurrentIndex(0)

        except Error as e:
            QMessageBox.critical(self, "Database Error", f"Error saving booking: {e}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CarBookingWidget()
    window.show()
    sys.exit(app.exec())
