
from database.db_connection import get_connection

conn = get_connection()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    username VARCHAR(100),
    hashed_password VARCHAR(255),
    role VARCHAR(20)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS queries(
    query_id INT AUTO_INCREMENT PRIMARY KEY,
    mail_id VARCHAR(150),
    mobile_number VARCHAR(20),
    query_heading VARCHAR(255),
    query_description TEXT,
    status VARCHAR(20),
    query_created_time DATETIME,
    query_closed_time DATETIME
)
""")

conn.commit()

cursor.close()
conn.close()

print("Tables Created Successfully")
