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




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    current_background_id = Column(Integer, primary_key=False )
    current_audio_track_id = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Tasks(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    priority = Column(Integer, primary_key=False )
    is_completed = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class FocusSessions(Base):
    __tablename__ = 'focus_sessions'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    task_id = Column(Integer, primary_key=False )
    duration_minutes = Column(Integer, primary_key=False )
    session_type = Column(String, primary_key=False )
    completed_at_dt = Column(DateTime, primary_key=False )


class Backgrounds(Base):
    __tablename__ = 'backgrounds'
    id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False )
    image_url = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class AudioTracks(Base):
    __tablename__ = 'audio_tracks'
    id = Column(Integer, primary_key=True, autoincrement=True )
    title = Column(String, primary_key=False )
    file_url = Column(String, primary_key=False )
    is_default = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


