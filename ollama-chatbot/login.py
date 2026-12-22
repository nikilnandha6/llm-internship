import psycopg

def login(username,password):
    connection=psycopg.connect(
        host="localhost",
        port=5432,
        dbname="chat_cli",
        user="postgres",
        password="Rapid@7651"
    )

    cursor=connection.cursor()

    cursor.execute(
        "SELECT user_id FROM users WHERE username = %s AND password = %s;",
        (username,password)
    )
    result=cursor.fetchone()
    if result:
        cursor.close()
        connection.close()
        return result[0]
    else:
        cursor.close()
        connection.close()
        return None
    