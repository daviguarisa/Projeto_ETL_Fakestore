from sqlalchemy import Column, Integer, String, Float, Foreignkey
from sqlalchemy.orm import relationship
from database_config import Base

class ProductModel(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    price = Column(Float)
    category = Column(String)

class UserModel(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True)
    email = Column(String)
    username = Column(String)
    firstname = Column(String)
    lastname = Column(String)
    city = Column(String)
    street = Column(String)
    number = Column(String)

class CartModel(Base):
    __tablename__ = "carrinhos"

    id = Column(Integer, primary_key=True)
    userId = Column(Integer, Foreignkey("usuarios.id"))
    date = Column(String)

    productId = Column(Integer, Foreignkey("produtos.id"))
    quantity = Column(Integer)

    usuario = relationship("UserModel", backref="carrinhos")
    produto = relationship("ProductModel")

