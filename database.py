

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a2f79345b164428cb61ec1352271530a-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzkxNzMyNTAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUzZWZkLTRmMDEtN2UxOS04ZWY1LTM2Y2IyZWJiY2QzZiJdfSwicnciOnsibnMiOlsiMDE5ZTNlZmQtNGYwMS03ZTE5LThlZjUtMzZjYjJlYmJjZDNmIl19fSwicmlkIjoiNWVmMWIwZDQtOTJjMC00N2ZlLWExMjQtMjgxZDgwMmVmZTk2In0.fwOSI0zPekosSszbAiTAujEtQUhkVKAFKtf1S7dKmuJyR6wu4ZMfjRLPc2ezH6VwymhYNn7_rpjiFIbOIOecCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

