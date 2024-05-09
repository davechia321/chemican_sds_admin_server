import sys

from app.core.security import get_password_hash
from app.db.session import SessionLocal

from sqlalchemy.orm import Session
from sqlalchemy import text


def init_db(
    db: Session,
    email: str,
    password: str,
) -> None:
    query = ""
    with open("app/asset/init.sql") as file:
        query = text(file.read().format(
            admin_user_email=email.replace("@", "+admin@"),
            client_user_email=email.replace("@", "+client@"),
            password_hash=get_password_hash(password),
        ))
        db.execute(query)

    db.commit()
    db.close()


if __name__ == "__main__":
    args = sys.argv
    init_db(db=SessionLocal(), email=args[1], password=args[2])
