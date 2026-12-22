import psycopg

def create_session(user_id):
    connection=psycopg.connect(
        host="localhost",
        port=5432,
        dbname="chat_cli",
        user="postgres",
        password="Rapid@7651"
    )

    cursor=connection.cursor()

    cursor.execute(
        "INSERT INTO chat_sessions (user_id) VALUES (%s) RETURNING session_id;",
        (user_id,)
    )
    result=cursor.fetchone()
    session_id=result[0]
    connection.commit()
    cursor.close()
    connection.close()
    return session_id

def save_message(session_id,role,content):
    connection=psycopg.connect(
        host="localhost",
        port=5432,
        dbname="chat_cli",
        user="postgres",
        password="Rapid@7651"
    )
    
    cursor=connection.cursor()

    cursor.execute(
        "INSERT INTO chat_messages (session_id,role,content) VALUES (%s,%s,%s);",
        (session_id,role,content)
   )
    connection.commit()
    cursor.close()
    connection.close()

def get_messages(session_id):
    connection=psycopg.connect(
        host="localhost",
        port=5432,
        dbname="chat_cli",
        user="postgres",
        password="Rapid@7651"
    )
        
    cursor=connection.cursor()
    
    cursor.execute(
        "SELECT role,content FROM chat_messages WHERE session_id=%s ORDER BY message_id ASC",
        (session_id,)
   )
    result=cursor.fetchall()

    cursor.close()
    connection.close()
    return result

def get_sessions(user_id):
    connection=psycopg.connect(
        host="localhost",
        port=5432,
        dbname="chat_cli",
        user="postgres",
        password="Rapid@7651"
    )

    cursor=connection.cursor()
    cursor.execute(
        "SELECT session_id,created_at FROM chat_sessions WHERE user_id=%s ORDER BY created_at DESC;",
        (user_id,)
    )
    result=cursor.fetchall()
    cursor.close()
    connection.close()
    return result