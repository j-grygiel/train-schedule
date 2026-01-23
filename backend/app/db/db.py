from sqlmodel import SQLModel, create_engine
from .models import Stops

# 1. Create tables to match GTFS
# 2. Import GTFS data into tables

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True) # TODO: remove echo in prod

# metadata is an instance of a class MetaData.
# Tables are registered in this metadata attribute when a class inherits form SQLModel and has table = True.
# create_all takes an engine and uses it to create all tables registered in the MetaData object
def init_db():
    SQLModel.metadata.create_all(engine) 