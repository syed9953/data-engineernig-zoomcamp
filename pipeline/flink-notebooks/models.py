from dataclasses import dataclass
import json
import dataclasses

@dataclass
class Genocide:
    place_id: str
    title: str
    lat: float
    lon: float
    cumulative_max: int  # epoch milliseconds

def event_from_row(row):
    return Genocide(
        place_id=str(row['place_id']),
        title=str(row['title']),
        lat=float(row['lat']),
        lon=float(row['lon']),
        cumulative_max=int(row['cumulative_max']),
    )

def json_serializer(data):
    return json.dumps(data).encode('utf-8')

def event_serealizer(event):
    event_dict = dataclasses.asdict(event)
    event_json = json_serializer(event_dict)
    return event_json


def event_deserealizer(data):
    event_data = data.decode('utf-8')
    event_dict = json.loads(event_data)
    return Genocide(**event_dict)
