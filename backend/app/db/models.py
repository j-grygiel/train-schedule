from sqlmodel import Field, SQLModel

# stop_id,stop_code,stop_name,stop_desc,stop_lat,stop_lon,zone_id,stop_url,location_type,parent_station,platform_code
class Stop(SQLModel, table=True):
    stop_id: str | None = Field(default=None, primary_key=True) # stop_id connects stop to stop_times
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
# 