import sqlite3
from sqlalchemy import create_engine, Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker

Base = declarative_base()

class Country(Base):
    __tablename__ = 'country'
    id = Column(Integer, primary_key=True)
    code = Column(String)
    name = Column(String)

class Category(Base):
    __tablename__ = "category"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

class Laureate(Base):
    __tablename__ = "laureate"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    gender = Column(String)
    born = Column(String)
    died = Column(String)
    bornCountry_id = Column(Integer, ForeignKey("country.id"))
    diedCountry_id = Column(Integer, ForeignKey("country.id"))

    bornCountry = relationship("Country", foreign_keys=[bornCountry_id])
    diedCountry = relationship("Country", foreign_keys=[diedCountry_id])
    prizes = relationship("Prize", back_populates="laureate")

class Prize(Base):
    __tablename__ = "prize"

    id = Column(Integer, primary_key=True)
    laureate_id = Column(Integer, ForeignKey("laureate.id"))
    category_id = Column(Integer, ForeignKey("category.id"))
    motivation = Column(String)
    year = Column(Integer)
    affiliation_id = Column(Integer, ForeignKey("country.id"))

    laureate = relationship("Laureate", back_populates="prizes")
    category = relationship("Category")
    affiliation = relationship("Country", foreign_keys=[affiliation_id])

def init_sqla(db_name):
    engine = create_engine(f'sqlite:///{db_name}')

    Session = sessionmaker(bind=engine)

    return Session()