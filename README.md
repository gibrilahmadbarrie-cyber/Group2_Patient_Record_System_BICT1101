# Patient Record Management System

A beginner-friendly desktop application built with Python OOP, PyQt6 and PostgreSQL for the PROG211 group project.

## Features
- Add, view, search, update and delete patient records (CRUD).
- PostgreSQL persistence.
- PyQt6 graphical user interface.
- OOP models demonstrating abstraction, encapsulation, inheritance and polymorphism.

## Requirements
- Python 3.10 or later
- PostgreSQL
- pip

## Setup
1. Install PostgreSQL and make sure its service is running.
2. Create a database named `patient_record_db` in pgAdmin or psql.
3. Open a terminal in this project folder.
4. Install dependencies:

   `python -m pip install -r requirements.txt`

5. Open `database.py` and set the PostgreSQL username and password. The default database name is `patient_record_db`.
6. Run the application:

   `python main.py`

The application creates the `patients` table automatically on first successful connection. You can also run `database/schema.sql` in pgAdmin's Query Tool.

## Optional environment variables
- `PRMS_DB_HOST` (default: localhost)
- `PRMS_DB_PORT` (default: 5432)
- `PRMS_DB_NAME` (default: patient_record_db)
- `PRMS_DB_USER` (default: postgres)
- `PRMS_DB_PASSWORD` (default: your_password)

## OOP demonstration
- `Person` is an abstract base class.
- `Patient` and `Doctor` inherit from `Person` (hierarchical inheritance).
- `get_role()` and `get_summary()` are overridden (polymorphism).
- `Patient` stores attributes privately and exposes controlled properties.
- `Appointment` includes class and static methods.
- `DatabaseManager` handles persistence separately from the GUI.

## Important
This is an academic prototype, not a certified clinical system. Do not enter real patient information. Before any real-world deployment, add authentication, role-based permissions, encryption, audit logs, backups, privacy controls and security testing.


## Project Structure

The project is organised into the following files and folders:

- database/ – Contains database-related files.
- gui/ – Contains graphical user interface components.
- models/ – Contains the object-oriented model classes.
- database.py – Handles PostgreSQL database connections and operations.
- main.py – Application entry point.
- main_window.py – Manages the main application window.
- patient.py – Handles patient-related operations.
- doctor.py – Contains doctor-related functionality.
- appointment.py – Handles appointment-related functionality.
- person.py – Defines the Person base class.
- requirements.txt – Lists the required Python packages.
- README.md – Provides project documentation and setup instructions.