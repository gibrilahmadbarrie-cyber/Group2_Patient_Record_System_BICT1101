"""PyQt6 graphical interface for patient record CRUD operations."""
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QComboBox, QDateEdit, QTextEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox, QLabel, QHeaderView,
    QGroupBox
)
from PyQt6.QtCore import QDate
from models.patient import Patient


class MainWindow(QMainWindow):
    def __init__(self, database):
        super().__init__()
        self.database = database
        self.selected_patient_id = None
        self.patient_records = []
        self.setWindowTitle("Patient Record Management System")
        self.resize(1100, 700)
        self.build_interface()
        self.load_patients()

    def build_interface(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        heading = QLabel("PATIENT RECORD MANAGEMENT SYSTEM")
        heading.setStyleSheet("font-size: 20px; font-weight: bold; padding: 8px;")
        root.addWidget(heading)

        form_box = QGroupBox("Patient Information")
        form = QFormLayout(form_box)
        self.first_name = QLineEdit()
        self.last_name = QLineEdit()
        self.gender = QComboBox()
        self.gender.addItems(["Male", "Female", "Other"])
        self.dob = QDateEdit()
        self.dob.setCalendarPopup(True)
        self.dob.setDisplayFormat("yyyy-MM-dd")
        self.dob.setDate(QDate.currentDate())
        self.phone = QLineEdit()
        self.address = QLineEdit()
        self.condition = QTextEdit()
        self.condition.setFixedHeight(65)

        form.addRow("First name:", self.first_name)
        form.addRow("Last name:", self.last_name)
        form.addRow("Gender:", self.gender)
        form.addRow("Date of birth:", self.dob)
        form.addRow("Phone:", self.phone)
        form.addRow("Address:", self.address)
        form.addRow("Medical condition / notes:", self.condition)
        root.addWidget(form_box)

        buttons = QHBoxLayout()
        self.add_button = QPushButton("Add Patient")
        self.update_button = QPushButton("Update Selected")
        self.delete_button = QPushButton("Delete Selected")
        self.clear_button = QPushButton("Clear Form")
        for button in (self.add_button, self.update_button,
                       self.delete_button, self.clear_button):
            buttons.addWidget(button)
        root.addLayout(buttons)

        search_row = QHBoxLayout()
        self.search = QLineEdit()
        self.search.setPlaceholderText("Search by patient ID, first name, surname or phone")
        self.search_button = QPushButton("Search")
        self.refresh_button = QPushButton("Show All")
        search_row.addWidget(self.search)
        search_row.addWidget(self.search_button)
        search_row.addWidget(self.refresh_button)
        root.addLayout(search_row)

        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels([
            "ID", "First Name", "Last Name", "Gender",
            "Date of Birth", "Phone", "Address", "Medical Notes"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        root.addWidget(self.table)

        self.status = QLabel("Ready")
        root.addWidget(self.status)

        self.add_button.clicked.connect(self.add_patient)
        self.update_button.clicked.connect(self.update_patient)
        self.delete_button.clicked.connect(self.delete_patient)
        self.clear_button.clicked.connect(self.clear_form)
        self.search_button.clicked.connect(self.search_patients)
        self.refresh_button.clicked.connect(lambda: self.load_patients())
        self.table.itemSelectionChanged.connect(self.select_patient)

    def make_patient(self):
        first = self.first_name.text().strip()
        last = self.last_name.text().strip()
        if not first or not last:
            raise ValueError("First name and last name are required.")
        return Patient(
            first, last, self.gender.currentText(),
            self.dob.date().toString("yyyy-MM-dd"),
            self.phone.text(), self.address.text(),
            self.condition.toPlainText()
        )

    def add_patient(self):
        try:
            patient = self.make_patient()
            new_id = self.database.add_patient(patient)
            self.load_patients()
            self.clear_form()
            self.status.setText(f"Patient added successfully. Patient ID: {new_id}")
        except Exception as exc:
            QMessageBox.warning(self, "Cannot add patient", str(exc))

    def update_patient(self):
        if self.selected_patient_id is None:
            QMessageBox.information(self, "Select a record", "Select a patient row first.")
            return
        try:
            patient = self.make_patient()
            changed = self.database.update_patient(self.selected_patient_id, patient)
            self.load_patients()
            self.clear_form()
            self.status.setText("Patient updated successfully." if changed else "No record changed.")
        except Exception as exc:
            QMessageBox.warning(self, "Cannot update patient", str(exc))

    def delete_patient(self):
        if self.selected_patient_id is None:
            QMessageBox.information(self, "Select a record", "Select a patient row first.")
            return
        answer = QMessageBox.question(
            self, "Confirm deletion",
            "Are you sure you want to permanently delete this patient record?"
        )
        if answer == QMessageBox.StandardButton.Yes:
            try:
                self.database.delete_patient(self.selected_patient_id)
                self.load_patients()
                self.clear_form()
                self.status.setText("Patient deleted successfully.")
            except Exception as exc:
                QMessageBox.warning(self, "Cannot delete patient", str(exc))

    def load_patients(self, search_text=""):
        rows = self.database.get_patients(search_text)
        self.patient_records = rows
        self.table.setRowCount(len(rows))
        for row_index, record in enumerate(rows):
            values = [
                record["patient_id"], record["first_name"], record["last_name"],
                record["gender"], str(record["date_of_birth"]),
                record["phone"] or "", record["address"] or "",
                record["medical_condition"] or ""
            ]
            for col_index, value in enumerate(values):
                self.table.setItem(row_index, col_index, QTableWidgetItem(str(value)))
        self.status.setText(f"{len(rows)} patient record(s) displayed.")

    def search_patients(self):
        self.load_patients(self.search.text().strip())

    def select_patient(self):
        selected = self.table.selectedItems()
        if not selected:
            return
        row = selected[0].row()
        self.selected_patient_id = int(self.table.item(row, 0).text())
        self.first_name.setText(self.table.item(row, 1).text())
        self.last_name.setText(self.table.item(row, 2).text())
        self.gender.setCurrentText(self.table.item(row, 3).text())
        date_value = QDate.fromString(self.table.item(row, 4).text(), "yyyy-MM-dd")
        self.dob.setDate(date_value)
        self.phone.setText(self.table.item(row, 5).text())
        self.address.setText(self.table.item(row, 6).text())
        self.condition.setPlainText(self.table.item(row, 7).text())

    def clear_form(self):
        self.selected_patient_id = None
        self.first_name.clear()
        self.last_name.clear()
        self.gender.setCurrentIndex(0)
        self.dob.setDate(QDate.currentDate())
        self.phone.clear()
        self.address.clear()
        self.condition.clear()
        self.table.clearSelection()
