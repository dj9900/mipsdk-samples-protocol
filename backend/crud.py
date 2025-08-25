from sqlalchemy.orm import Session
from . import models, schemas

def get_camera_by_rtsp_url(db: Session, rtsp_url: str):
    return db.query(models.Camera).filter(models.Camera.rtsp_url == rtsp_url).first()

def get_camera(db: Session, camera_id: int):
    return db.query(models.Camera).filter(models.Camera.id == camera_id).first()

def create_camera(db: Session, camera: schemas.CameraCreate):
    db_camera = models.Camera(**camera.dict())
    db.add(db_camera)
    db.commit()
    db.refresh(db_camera)
    return db_camera

def update_camera_settings(db: Session, camera_id: int, settings: dict):
    db_camera = get_camera(db, camera_id)
    if db_camera:
        db_camera.settings = settings
        db.commit()
        db.refresh(db_camera)
    return db_camera
