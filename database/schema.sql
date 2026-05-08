-- MAXaid Database Schema (Version 3.0)

-- Users Table
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Hospitals Table
CREATE TABLE IF NOT EXISTS hospitals (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT,
    specialty TEXT,
    rating REAL,
    contact_info TEXT
);

-- Treatments Table
CREATE TABLE IF NOT EXISTS treatments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    avg_cost REAL,
    recovery_time TEXT,
    affordability_tier TEXT -- (Low, Medium, High)
);

-- Financing Plans Table
CREATE TABLE IF NOT EXISTS financing_plans (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    interest_rate REAL,
    max_tenure_months INTEGER,
    provider TEXT,
    min_credit_score INTEGER
);

-- Recommendation History Table
CREATE TABLE IF NOT EXISTS recommendation_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    treatment_id INTEGER,
    hospital_id INTEGER,
    financing_plan_id INTEGER,
    recommendation_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    score REAL,
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (treatment_id) REFERENCES treatments(id),
    FOREIGN KEY (hospital_id) REFERENCES hospitals(id),
    FOREIGN KEY (financing_plan_id) REFERENCES financing_plans(id)
);

-- Mapping Treatments to Financing Plans (Many-to-Many)
CREATE TABLE IF NOT EXISTS treatment_financing (
    treatment_id INTEGER,
    financing_plan_id INTEGER,
    PRIMARY KEY (treatment_id, financing_plan_id),
    FOREIGN KEY (treatment_id) REFERENCES treatments(id),
    FOREIGN KEY (financing_plan_id) REFERENCES financing_plans(id)
);
