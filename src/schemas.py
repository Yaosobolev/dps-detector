from pydantic import BaseModel
from typing import Literal

class LocationCoordinates(BaseModel):
   lat: float   
   lon: float

class DPSReport(BaseModel):
    is_gai: bool
    raw_text: str
    location: str | None = None
    location_type: Literal["address", "party"] | None = None
    coordinates: LocationCoordinates | None = None

class BatchInput(BaseModel):
    messages: list[str]

class BatchDPSResponse(BaseModel):
    reports: list[DPSReport]

