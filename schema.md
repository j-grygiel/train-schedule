# Schema

## Key Files

`stops.txt`

Stations, platoforms, bays.

- Find `stop_id`(s) corresponding to Ormiston Station.
- Group platoforms under a station

```
stop_id,stop_code,stop_name,stop_desc,stop_lat,stop_lon,zone_id,stop_url,location_type,parent_station,platform_code
```

---

`stop_times.txt`

Scheduled times a trip serves each stop.

- Filter by `stop_id` to get departures from Ormiston
- Time may axceed `24:00:00`

```
trip_id,arrival_time,departure_time,stop_id,stop_sequence,pickup_type,drop_off_type
```

---

`trips.txt`

Defines individual vehicle journeys

- Links stop times to:
    - a route
    - a serice calendar
    - a destination / direction

```
route_id,service_id,trip_id,trip_headsign,direction_id,block_id,shape_id
```

---

`routes.txt`

Human-readable route information

```
route_id,route_short_name,route_long_name,route_desc,route_type,route_url,route_color,route_text_color
```

---

`calendar.txt`

Base service schedule

- Determines which trip runs on which weekdays
- Filters out trips that do not operate on the chosen date

```
service_id,monday,tuesday,wednesday,thursday,friday,saturday,sunday,start_date,end_date
```

---

`calendar_dates.txt`

Exceptions to `calendar.txt`

- `exception_type = 1` -> add service
- `exception_type = 2` -> remove service

- Useful for public holidays, disruptions and special timetables.

```
service_id,date,exception_type
```

---

`agency.txt`

Timezone information for correct time interpration

```

agency_name,agency_url,agency_timezone,agency_lang,agency_phone
Translink,https://translink.com.au/,Australia/Brisbane,en,13 12 30
```

---

`feed_info.txt`

- Feed metadata
    - version
    - validity dates
