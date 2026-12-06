"""PostgreSQL connection and patient data-access operations."""
import os
import psycopg2
from psycopg2.extras import RealDictCursor


class DatabaseManager:
    """Manages the PostgreSQL connection and patient CRUD operations."""

    def __init__(self):
        # Change these values or set matching environment variables.
        self.host = os.getenv("PRMS_DB_HOST", "localhost")
        self.port = os.getenv("PRMS_DB_PORT", "5432")
        self.database = os.getenv("PRMS_DB_NAME", "patient_record_db")
        self.user = os.getenv("PRMS_DB_USER", "postgres")
        self.password = os.getenv("PRMS_DB_PASSWORD", "ahmadbarrie@321465")
        self.connection = None

    def connect(self):
        self.connection = psycopg2.connect(
            host=self.host, port=self.port, dbname=self.database,
            user=self.user, password=self.password
        )
        self.connection.autocommit = False

    def initialize_database(self):
        """Create the patients table if it does not already exist."""
        sql = """
        CREATE TABLE IF NOT EXISTS patients (
            patient_id SERIAL PRIMARY KEY,
            first_name VARCHAR(60) NOT NULL,
            last_name VARCHAR(60) NOT NULL,
            gender VARCHAR(20) NOT NULL,
            date_of_birth DATE NOT NULL,
            phone VARCHAR(30),
            address TEXT,
            medical_condition TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        with self.connection.cursor() as cursor:
            cursor.execute(sql)
        self.connection.commit()

    def add_patient(self, patient):
        sql = """
        INSERT INTO patients
        (first_name, last_name, gender, date_of_birth, phone, address, medical_condition)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        RETURNING patient_id;
        """
        values = (
            patient.first_name, patient.last_name, patient.gender,
            patient.date_of_birth, patient.phone, patient.address,
            patient.medical_condition
        )
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(sql, values)
                new_id = cursor.fetchone()[0]
            self.connection.commit()
            return new_id
        except Exception:
            self.connection.rollback()
            raise

    def get_patients(self, search_text=""):
        sql = """
        SELECT patient_id, first_name, last_name, gender, date_of_birth,
               phone, address, medical_condition, created_at
        FROM patients
        WHERE (%s = '')
           OR (CAST(patient_id AS TEXT) ILIKE %s)
           OR (first_name ILIKE %s)
           OR (last_name ILIKE %s)
           OR (phone ILIKE %s)
        ORDER BY patient_id DESC;
        """
        pattern = f"%{search_text}%"
        with self.connection.cursor(cursor_factory=RealDictCursor) as cursor:
            cursor.execute(sql, (search_text, pattern, pattern, pattern, pattern))
            return cursor.fetchall()

    def update_patient(self, patient_id, patient):
        sql = """
        UPDATE patients SET first_name=%s, last_name=%s, gender=%s,
            date_of_birth=%s, phone=%s, address=%s, medical_condition=%s
        WHERE patient_id=%s;
        """
        values = (
            patient.first_name, patient.last_name, patient.gender,
            patient.date_of_birth, patient.phone, patient.address,
            patient.medical_condition, patient_id
        )
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(sql, values)
                changed = cursor.rowcount
            self.connection.commit()
            return changed
        except Exception:
            self.connection.rollback()
            raise

    def delete_patient(self, patient_id):
        try:
            with self.connection.cursor() as cursor:
                cursor.execute("DELETE FROM patients WHERE patient_id=%s;", (patient_id,))
                deleted = cursor.rowcount
            self.connection.commit()
            return deleted
        except Exception:
            self.connection.rollback()
            raise

    def close(self):
        if self.connection is not None:
            self.connection.close()
            self.connection = None
