import sqlite3

def get_user_emails(db_path):
    connection = sqlite3.connect(db_path)
    cursor = connection.cursor()

    cursor.execute("SELECT email FROM users")
    rows = cursor.fetchall()

    connection.close()

    # z [(email,), (email,)] → [email, email]
    return [row[0] for row in rows]


if __name__ == "__main__":
    db_path = r"C:\\Users\\Zuzana\\Documents\\coding\DA-CYBER\\Materialy\\czechitas.db"
    
    emails = get_user_emails(db_path)
    print(emails)
