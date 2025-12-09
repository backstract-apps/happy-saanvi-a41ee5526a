from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Activities(Base):
    __tablename__ = 'activities'
    activity_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    activity_type = Column(String, primary_key=False, autoincrement=True )
    duration_minutes = Column(Integer, primary_key=False )
    calories_burned = Column(Integer, primary_key=False )
    activity_date = Column(Date, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    full_name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    password_hash = Column(String, primary_key=False, autoincrement=True )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class HealthMetrics(Base):
    __tablename__ = 'health_metrics'
    metric_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    date = Column(Date, primary_key=False, autoincrement=True )
    weight = Column(String, primary_key=False, autoincrement=True )
    blood_pressure = Column(String, primary_key=False, autoincrement=True )
    heart_rate = Column(Integer, primary_key=False )
    calories = Column(Integer, primary_key=False )


class SleepTracking(Base):
    __tablename__ = 'sleep_tracking'
    sleep_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    sleep_hours = Column(String, primary_key=False, autoincrement=True )
    sleep_date = Column(Date, primary_key=False, autoincrement=True )


class WaterTracking(Base):
    __tablename__ = 'water_tracking'
    water_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    date = Column(Date, primary_key=False, autoincrement=True )
    glasses = Column(Integer, primary_key=False )


