from dadata import Dadata
from src.config import CITY  


def get_coordinates(client: Dadata, location_name: str) -> dict | None:
    if not location_name:
        return None
        
    try:
        full_query = f"{CITY} {location_name}"
        
        result = client.clean("address", full_query)
        
        lat = result.get("geo_lat")
        lon = result.get("geo_lon")
        
        if lat and lon:
            return {"lat": float(lat), "lon": float(lon)}
            
    except Exception as e:
        print(f"Ошибка геокодирования DaData: {e}")
        
    return None