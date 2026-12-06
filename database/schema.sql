-- Patient Record Management System database schema
-- Create the database separately, then connect to patient_record_db.
CREATE TABLE IF NOT EXISTS patients (
    patient_id SERIAL PRIMARY KEY,
    first_name VARCHAR(60) NOT NULL,
    last_name VARCHAR(60) NOT NULL,
    gender VARCHAR(20) NOT NULL CHECK (gender IN ('Male', 'Female', 'Other')),
    date_of_birth DATE NOT NULL,
    phone VARCHAR(30),
    address TEXT,
    medical_condition TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Optional demonstration records. Run only if sample data is needed.
INSERT INTO patients
(first_name, last_name, gender, date_of_birth, phone, address, medical_condition)
VALUES
('Aminata', 'Kamara', 'Female', '1998-04-12', '076000001', 'Freetown', 'Routine check-up'),
('Mohamed', 'Sesay', 'Male', '1987-09-21', '077000002', 'Bo', 'Malaria follow-up'),
('Isata', 'Conteh', 'Female', '2001-01-05', '078000003', 'Makeni', 'General consultation')
ON CONFLICT DO NOTHING;
