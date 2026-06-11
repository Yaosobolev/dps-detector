from pydantic import BaseModel

class LocationCoordinates(BaseModel):
    latitude: float
    longitude: float

class DPSReport(BaseModel):
    is_gai: bool
    raw_text: str
    location: str | None = None
    coordinates: LocationCoordinates | None = None

class BatchInput(BaseModel):
    messages: list[str]

class BatchDPSResponse(BaseModel):
    reports: list[DPSReport]

