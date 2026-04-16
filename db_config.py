import mysql.connector
def get_db_connection():
    return mysql.connector.connect(
        host='localhost',
        user="root",
        password="venu@8978473782",
        database="logaudit_db"
    )