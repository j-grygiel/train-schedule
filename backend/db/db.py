from sqlmodel import Field, SQLModel, create_engine

# 1. Create tables to match GTFS
# 2. Import GTFS data into tables

# stop_id,stop_code,stop_name,stop_desc,stop_lat,stop_lon,zone_id,stop_url,location_type,parent_station,platform_code
class Stops(SQLModel, table=True):
    stop_id: int | None = Field(default=None, primary_key=True) # stop_id connects stop to stop_times
    stop_code: int
    stop_name: str
    stop_desc: str | None
    stop_lat: float | None
    stop_lon: float | None
    zone_id: int | None
    stop_url: str | None
    location_type: int | None
    parent_station: str | None
    platform_code: str | None

sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True) # TODO: remove echo in prod

SQLModel.metadata.create_all(engine)