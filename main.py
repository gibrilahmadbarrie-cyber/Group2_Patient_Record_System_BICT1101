"""Application entry point for the Patient Record Management System."""
import sys
from PyQt6.QtWidgets import QApplication, QMessageBox
from database import DatabaseManager
from gui.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    db = DatabaseManager()
    try:
        db.connect()
        db.initialize_database()
    except Exception as exc:
        QMessageBox.critical(
            None, "Database connection error",
            "Could not connect to PostgreSQL.\n"
            "Check database.py settings and make sure PostgreSQL is running.\n\n"
            f"Details: {exc}"
        )
        return 1

    window = MainWindow(db)
    window.show()
    result = app.exec()
    db.close()
    return result


if __name__ == "__main__":
    sys.exit(main())
