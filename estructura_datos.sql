
CREATE DATABASE IF NOT EXISTS saludvida_db;
USE saludvida_db;

CREATE TABLE medico (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nombre_completo VARCHAR(100) NOT NULL,
    rut VARCHAR(12) NOT NULL UNIQUE,
    especialidad VARCHAR(50) NOT NULL,
    correo VARCHAR(255) NOT NULL UNIQUE,
    telefono VARCHAR(15)
);

INSERT INTO medico (nombre_completo, rut, especialidad, correo, telefono) VALUES
('Dr. Juan Pérez Soto', '12345678-9', 'Cardiología', 'jperez@saludvida.cl', '987654321'),
('Dra. María González Ruiz', '87654321-5', 'Pediatría', 'mgonzalez@saludvida.cl', '912345678');

CREATE TABLE paciente (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nombre_completo VARCHAR(100) NOT NULL,
    rut VARCHAR(12) NOT NULL UNIQUE,
    fecha_nacimiento DATE NOT NULL,
    sexo CHAR(1) NOT NULL CHECK (sexo IN ('M','F','O')),
    telefono VARCHAR(15)
);

INSERT INTO paciente (nombre_completo, rut, fecha_nacimiento, sexo, telefono) VALUES
('Carlos Muñoz Vega', '11222333-4', '1990-05-15', 'M', '987111222'),
('Fernanda Ruiz Torres', '22333444-5', '1995-09-22', 'F', '954789321');


CREATE TABLE cita (
    id INTEGER PRIMARY KEY AUTO_INCREMENT,
    paciente_id INTEGER NOT NULL,
    medico_id INTEGER NOT NULL,
    especialidad VARCHAR(50) NOT NULL,
    fecha_cita DATE NOT NULL,
    hora_cita TIME NOT NULL,
    observaciones TEXT,

    CONSTRAINT fk_cita_paciente
        FOREIGN KEY (paciente_id) REFERENCES paciente(id)
        ON DELETE CASCADE ON UPDATE CASCADE,

    CONSTRAINT fk_cita_medico
        FOREIGN KEY (medico_id) REFERENCES medico(id)
        ON DELETE CASCADE ON UPDATE CASCADE
);

INSERT INTO cita (paciente_id, medico_id, especialidad, fecha_cita, hora_cita, observaciones) VALUES
(1, 1, 'Cardiología', '2025-11-20', '10:00', 'Control de presión arterial.'),
(2, 2, 'Pediatría', '2025-11-22', '15:30', 'Revisión anual del niño sano.');
