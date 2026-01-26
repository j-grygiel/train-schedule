from sqlmodel import Field, SQLModel

# stop_id,stop_code,stop_name,stop_desc,stop_lat,stop_lon,zone_id,stop_url,location_type,parent_station,platform_code
class Stop(SQLModel, table=True):
    stop_id: str | None = Field(default=None, primary_key=True) # stored as str because not all stop_ids are ints in data
    # stop_code: int
    stop_name: str
    # stop_desc: str | None
    # stop_lat: float | None
    # stop_lon: float | None
    # zone_id: int | None
    # stop_url: str | None
    # location_type: int | None
    parent_station: str | None
    platform_code: str | None

# trip_id,arrival_time,departure_time,stop_id,stop_sequence,pickup_type,drop_off_type
class StopTime(SQLModel, table=True):
    trip_id: str | None = Field(default=None, primary_key=True)
    stop_sequence: int | None = Field(primary_key=True)
    arrival_seconds: int
    departure_seconds: int
    stop_id: str