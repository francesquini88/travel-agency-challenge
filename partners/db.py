import os
from sqlalchemy import create_engine, MetaData, Table, Column, Integer, String, JSON, ForeignKey

engine = create_engine(os.getenv(
    "DATABASE_URL", "postgresql+psycopg://travel:travel@localhost:5432/travel"
))
metadata = MetaData()
agencies = Table("agencies", metadata, Column("id", Integer, primary_key=True),
                 Column("payload", JSON, nullable=False))
trips = Table("trips", metadata, Column("id", Integer, primary_key=True),
              Column("agency_id", ForeignKey("agencies.id"), nullable=False),
              Column("payload", JSON, nullable=False))
reservations = Table("reservations", metadata, Column("id", Integer, primary_key=True),
                     Column("trip_id", ForeignKey("trips.id"), nullable=False),
                     Column("payload", JSON, nullable=False))
travelers = Table("travelers", metadata, Column("id", Integer, primary_key=True),
                  Column("reservation_id", ForeignKey("reservations.id"), nullable=False),
                  Column("payload", JSON, nullable=False))
tours = Table("tours", metadata, Column("id", Integer, primary_key=True),
              Column("reservation_id", ForeignKey("reservations.id"), nullable=False),
              Column("payload", JSON, nullable=False))
accommodations = Table("accommodations", metadata, Column("id", Integer, primary_key=True),
                       Column("reservation_id", ForeignKey("reservations.id"), nullable=False),
                       Column("payload", JSON, nullable=False))
