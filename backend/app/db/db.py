from sqlmodel import SQLModel, Session, create_engine
from .models import Stop
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
STOP_PATH = BASE_DIR / "backend" / "app" / "db" / "data" / "SEQ_GTFS" / "stops.txt"

SQLITE_PATH = BASE_DIR / "backend" / "app" / "db" / "data" / "database.db"
SQLITE_URL = f"sqlite:///{SQLITE_PATH}"

engine = create_engine(SQLITE_URL, echo=True) # TODO: remove echo in prod

def create_stops():
    """
    Add stops to database from static SEQ_GTFS txt file.
    """
    with Session(engine) as session:
        with open(STOP_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                stop = Stop(stop_id=row["stop_id"], stop_name=row["stop_name"], parent_station=row["parent_station"], platform_code=row["platform_code"])
                session.add(stop)

        session.commit()

# metadata is an instance of a class MetaData.
# Tables are registered in this metadata attribute when a class inherits form SQLModel and has table = True.
# create_all takes an engine and uses it to create all tables registered in the MetaData object
def init_db():
    SQLModel.metadata.create_all(engine) 