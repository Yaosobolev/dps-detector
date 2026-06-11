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

def get_coordinates_v2(client: Dadata, location_name: str, location_type: str) -> dict | None:
    if not location_name or not location_type:
        return None
        
    query = f"{CITY} {location_name}"
    
    try:
        if location_type == "address":
            response = client.suggest(
                name="address",
                query=query,
                count=1,
                from_bound={"value": "city"},
                to_bound={"value": "house"}
            )
            
            if response:
                data = response[0].get("data", {})
                lat = data.get("geo_lat")
                lon = data.get("geo_lon")
                
                if lat and lon:
                    return {"lat": float(lat), "lon": float(lon)}

        elif location_type == "party":
            response = client.suggest(
                name="party",
                query=query,
                count=1
            )
            
            if response:
                party_data = response[0].get("data", {})
                address_obj = party_data.get("address", {})
                address_data = address_obj.get("data", {}) if address_obj else {}
                
                lat = address_data.get("geo_lat")
                lon = address_data.get("geo_lon")
                
                if lat and lon:
                    return {"lat": float(lat), "lon": float(lon)}
                    
    except Exception as e:
        print(f"Ошибка парсинга DaData JSON ({location_type}): {e}")
        
    return None