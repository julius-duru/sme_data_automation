import mysql.connector
from config import DB_CONFIG

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)


def log_activity(user_id, action, ip):

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO activity_logs(user_id, action, ip_address)
    VALUES (%s,%s,%s)
    """

    cursor.execute(query, (user_id, action, ip))
    conn.commit()

    cursor.close()
    conn.close()