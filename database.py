

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-d4c90a7c111843f5a7f0f396ec0eeb9c-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NjY2NDI3NDMsInAiOnsicm9hIjp7Im5zIjpbIjc0Y2JlMjVkLTkwNzEtNDRhZC1iYWVlLTJiOWU1NzIzMzAyYyJdfSwicnciOnsibnMiOlsiNzRjYmUyNWQtOTA3MS00NGFkLWJhZWUtMmI5ZTU3MjMzMDJjIl19fSwicmlkIjoiNzk4N2IxOTctOGI2OS00NDViLWJkMTktZTI5NGIzOGQ5ODJkIn0.0_M7FD3IHMmcVs515CXljD-RHKw7APgJSOSCq8X0gc2ovJyIVETHDuYdHyulAA0l7BUqthReWCCwTVZT4RXjCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

