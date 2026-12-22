import psycopg

def register(username,password):
    connection=psycopg.connect(
        host="localhost",
        port=5432,
        dbname="chat_cli",
        user="postgres",
        password="Rapid@7651"
    )

    cursor=connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (%s, %s)",
            (username,password)
        )
        connection.commit()
        cursor.close()
        connection.close()
        return True
    except psycopg.errors.UniqueViolation:
        connection.rollback()
        cursor.close()
        connection.close()
        return False

