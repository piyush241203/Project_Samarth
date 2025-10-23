# build_db.py
import sqlite3
import pandas as pd

def create_db():
    conn = sqlite3.connect("gov_data.db")
    cursor = conn.cursor()

    cursor.execute("DROP TABLE IF EXISTS schemes;")
    cursor.execute("""
        CREATE TABLE schemes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scheme_name TEXT,
            description TEXT,
            ministry TEXT,
            beneficiaries TEXT,
            launch_year TEXT
        );
    """)

    sample_data = [
        (
            "Pradhan Mantri Awas Yojana (PMAY)",
            "Provides affordable housing for urban and rural poor with subsidies and credit-linked assistance.",
            "Ministry of Housing and Urban Affairs",
            "Urban & Rural Poor",
            "2015"
        ),
        (
            "Digital India Initiative",
            "Aims to transform India into a digitally empowered society and knowledge economy.",
            "Ministry of Electronics and Information Technology",
            "Citizens, Startups, Students",
            "2014"
        ),
        (
            "Startup India Scheme",
            "Encourages entrepreneurship with tax benefits, funding support, and simplified compliance.",
            "Ministry of Commerce and Industry",
            "Entrepreneurs, Startups",
            "2016"
        ),
        (
            "Ayushman Bharat - Pradhan Mantri Jan Arogya Yojana (PM-JAY)",
            "Provides health insurance coverage up to ₹5 lakh per family per year for secondary and tertiary care.",
            "Ministry of Health and Family Welfare",
            "Economically Weaker Sections",
            "2018"
        ),
        (
            "Pradhan Mantri Kisan Samman Nidhi (PM-KISAN)",
            "Provides income support of ₹6,000 per year to all landholding farmer families in India.",
            "Ministry of Agriculture and Farmers Welfare",
            "Farmers",
            "2019"
        ),
    ]

    cursor.executemany("""
        INSERT INTO schemes (scheme_name, description, ministry, beneficiaries, launch_year)
        VALUES (?, ?, ?, ?, ?)
    """, sample_data)

    conn.commit()
    conn.close()
    print("✅ Database created and populated successfully!")

if __name__ == "__main__":
    create_db()
