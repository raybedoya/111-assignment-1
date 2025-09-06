from flask import Flask, jsonify, request
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    Date,
    Foreignkey,
    Enum,

)

from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import date


#create flask app 
app = Flask(__name__)

engine = create_engine("sqlite:///budget_manager.db") # way to connect to database
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

#define models
class User(Base):
    __table__= "users"
    id = Column(Integer, primary_key=True)
    username = Column(String(10), unique=True, nullable=False)
    password = Column(String(30), nullable=False)
    expenses = relationship("Expense", back_populates="user")

class Expense(Base):
    __tablename__= "expenses"
    id = Column(Integer, primary_key=True)
    description = Column(String(200))
    amount = Column(Float, nullable=False)
    date = Column(Date, nullable=False, default=date.today)
    category = Column(Enum("Food", "Education", "Education"), nullable=False)
    user_id = Column(Integer, Foreignkey("users.id"))
    user = relationship("User", back_populates="expenses")

    Base.metadata.create_all(engine)

#health check route to check if backend is working
@app.get("/api/health")
def health_check():
    return jsonify({"status": "OK"}), 200


#create or inserta  new user. user routes

@app.post("/api/register")
def register_user():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    existing_user = session.query(User).filter_by(username=username).first()
    if existing_user is not None:
        return jsonify({"Username already taken"})

    print(data)
    print(username)
    print(password)

    new_user = User(username=username, password=password)
    session.add(new_user)
    session.commit()

    return jsonify({"message": "User registered successfully"}), 200

#login
@app.post("/api/login")
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"message": "Username and password required"}), 400
    
    return jsonify({"message": "Invalid Credentials"}), 401
    
    user = session.query(User).filter_by(username=username).first()


if __name__=="__main__":
    app.run(debug=True)


