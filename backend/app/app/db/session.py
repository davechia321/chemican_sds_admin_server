from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.config import settings

# デバッグの際はecho=TrueにするとSQLがLog出力される
engine = create_engine(settings.SQLALCHEMY_DATABASE_URI, pool_pre_ping=True, echo=None)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
