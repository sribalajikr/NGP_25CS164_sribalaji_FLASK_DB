from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Column, String, Integer, LargeBinary

db = SQLAlchemy()


class Electricity(db.Model):
    

    id = Column(Integer, primary_key=True, autoincrement=True)

    customer_name = Column(String(50))
    adhar_number = Column(String(12))
    consumer_number = Column(String(20))
    mobile_number = Column(String(10))

    address1 = Column(String(200))
    city = Column(String(50))
    state = Column(String(50))
    pincode = Column(String(6))

    gender = Column(String(10))
    meter_number = Column(String(20))
    connection_type = Column(String(20))

    email = Column(String(100))
    description = Column(String(300))
