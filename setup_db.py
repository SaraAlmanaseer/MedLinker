import mysql.connector

def create_database_and_tables():
    # الاتصال المبدئي لإنشاء قاعدة البيانات
    try:
        db = mysql.connector.connect(
            host="localhost",
            user="root",
            password=""
        )
        cursor = db.cursor()
        
        # إنشاء قاعدة البيانات
        cursor.execute("CREATE DATABASE IF NOT EXISTS medlinker_db")
        print("Database 'medlinker_db' is ready!")
        
        # الانتقال لاستخدام قاعدة البيانات
        cursor.execute("USE medlinker_db")

        # 1. جدول العيادات
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Clinics (
                clinic_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100),
                location VARCHAR(255)
            )
        """)

        # 2. جدول الأطباء
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Doctors (
                doctor_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100),
                email VARCHAR(100),
                phone VARCHAR(20),
                clinic_id INT,
                FOREIGN KEY (clinic_id) REFERENCES Clinics(clinic_id)
            )
        """)

        # 3. جدول المرضى
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS Patients (
                patient_id INT PRIMARY KEY AUTO_INCREMENT,
                name VARCHAR(100),
                email VARCHAR(100),
                phone VARCHAR(20),
                gender VARCHAR(10)
            )
        """)

        print("Tables created successfully based on your ER Diagram!")
        db.close()
        
    except Exception as e:
        print(f"Make sure XAMPP is running! Error: {e}")

if _name_ == "_main_":
    create_database_and_tables()