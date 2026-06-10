from pydantic import BaseModel

class DPSReport(BaseModel):
    is_gai: bool
    raw_text: str

class BatchInput(BaseModel):
    messages: list[str]

class BatchDPSResponse(BaseModel):
    reports: list[DPSReport]