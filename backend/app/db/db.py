from sqlmodel import SQLModel, Session, create_engine
from .models import Stop, StopTime
import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[3]
STOP_PATH = BASE_DIR / "backend" / "app" / "db" / "data" / "SEQ_GTFS" / "stops.txt"
STOP_TIMES_PATH = BASE_DIR / "backend" / "app" / "db" / "data" / "SEQ_GTFS" / "stop_times.txt"

SQLITE_PATH = BASE_DIR / "backend" / "app" / "db" / "data" / "database.db"
SQLITE_URL = f"sqlite:///{SQLITE_PATH}"

engine = create_engine(SQLITE_URL, echo=True) # TODO: remove echo in prod


def gtfs_time_to_secs(t: str):
    """ Return time since service day begin in seconds """
    h_str, m_str, s_str = t.split(":")
    h = int(h_str)
    m = int(m_str)
    s = int(s_str)
    
    return h * 3600 + m * 60 + s 

def create_stops():
    """
    Add stops to database from static SEQ_GTFS txt.
    """
    with Session(engine) as session:
        with open(STOP_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:

                stop = Stop(stop_id=row["stop_id"],
                            stop_name=row["stop_name"],
                            parent_station=row["parent_station"],
                            platform_code=row["platform_code"])

                session.add(stop)

        session.commit()
        

def create_stop_times():
    """
    Add stop times to database from static SEQ_GTFS txt.
    """
    with Session(engine) as session:
        with open(STOP_TIMES_PATH, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:

                ariv_secs = gtfs_time_to_secs(row["arrival_time"])
                dept_secs = gtfs_time_to_secs(row["departure_time"])
                stop_seq = int(row["stop_sequence"]) if row["stop_sequence"] else None

                stop_time = StopTime(trip_id=row["trip_id"],
                                     stop_sequence=stop_seq,
                                     arrival_seconds=ariv_secs,
                                     departure_seconds=dept_secs,
                                     stop_id=row["stop_id"])
                
                session.add(stop_time)

            session.commit()

# metadata is an instance of a class MetaData.
# Tables are registered in this metadata attribute when a class inherits form SQLModel and has table = True.
# create_all takes an engine and uses it to create all tables registered in the MetaData object
def init_db():
    SQLModel.metadata.create_all(engine) 