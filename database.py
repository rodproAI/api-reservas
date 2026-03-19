from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

#Configuración de la Base de Datos
SQLALCHEMY_DATABASE_URL = "sqlite:///./reservas.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

class ReservaDB(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True, index=True)
    nombre_sala = Column(String, index=True)
    usuario = Column(String)
    fecha = Column(String)
    hora_inicio = Column(String)
    hora_fin = Column(String)
    proposito = Column(String, nullable=True)

#Dependencia de Base de Datos 
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()