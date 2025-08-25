from pydantic import BaseModel
from typing import Dict, Any

class CameraSettings(BaseModel):
    settings: Dict[str, Any]

class CameraBase(BaseModel):
    name: str
    location: str | None = None
    cluster: str | None = None
    ip_address: str | None = None
    rtsp_url: str
    settings: Dict[str, Any] | None = None

class CameraCreate(CameraBase):
    pass

class Camera(CameraBase):
    id: int
    status: str

    class Config:
        from_attributes = True
