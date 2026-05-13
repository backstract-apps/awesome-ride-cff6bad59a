

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-9c0aca8e783b484ab2a0a5fcfa8de16b-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg2NDQ2MjMsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUxZjdiLTE2MDEtN2VmOC1hZWExLTJhMzk4ODhlODdiYyJdfSwicnciOnsibnMiOlsiMDE5ZTFmN2ItMTYwMS03ZWY4LWFlYTEtMmEzOTg4OGU4N2JjIl19fSwicmlkIjoiMGZhZTA4OTgtYmVlNS00YjFmLWI4Y2ItMzI2NGQ4ZTA4M2QzIn0.qqlBBsBtGLCdqzEWNiLo-JY3CQrukErmiSKrvExTP7kDAVANtMmjh7Kw_PjI4RZHb2W1qFQUt_ZL3IypLGsoDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

