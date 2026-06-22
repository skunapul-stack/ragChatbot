import bcrypt
from database import cursor, conn


def create_account(username, password):

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    try:
        cursor.execute(
            "INSERT INTO users(username,password) VALUES (?,?)",
            (username, hashed)
        )
        conn.commit()
        return True
    except:
        return False


def login(username, password):

    cursor.execute(
        "SELECT password FROM users WHERE username=?",
        (username,)
    )

    data = cursor.fetchone()

    if data:
        return bcrypt.checkpw(password.encode(), data[0])

    return False