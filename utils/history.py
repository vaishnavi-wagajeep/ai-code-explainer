from utils.db import get_connection

# ✅ SAVE HISTORY (UPDATED)
def save_history(user_id, code, response, task, session_id=None, model_id=None):
    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO history 
            (user_id, code, response, task, session_id, model_id) 
            VALUES (%s, %s, %s, %s, %s, %s)
            """,
            (user_id, code, response, task, session_id, model_id)
        )

        conn.commit()

    except Exception as e:
        print("DB ERROR:", str(e))

    finally:
        conn.close()


# ✅ GET USER HISTORY (NO CHANGE)
def get_user_history(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT code, response, task, created_at FROM history WHERE user_id=%s ORDER BY created_at DESC",
        (user_id,)
    )

    data = cursor.fetchall()
    conn.close()

    return data