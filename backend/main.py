from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

from . import crud, models, schemas
from .database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

app = FastAPI()


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


from .analytics import engine

@app.post("/cameras/", response_model=schemas.Camera)
def create_camera(camera: schemas.CameraCreate, db: Session = Depends(get_db)):
    db_camera = crud.get_camera_by_rtsp_url(db, rtsp_url=camera.rtsp_url)
    if db_camera:
        raise HTTPException(status_code=400, detail="RTSP URL already registered")
    return crud.create_camera(db=db, camera=camera)


@app.post("/cameras/{camera_id}/analyze", status_code=202)
def analyze_camera(camera_id: int, db: Session = Depends(get_db)):
    db_camera = crud.get_camera(db, camera_id=camera_id)
    if db_camera is None:
        raise HTTPException(status_code=404, detail="Camera not found")

    if (
        db_camera.settings
        and "intrusion_detection" in db_camera.settings
        and db_camera.settings["intrusion_detection"].get("enabled")
    ):
        area_of_interest = db_camera.settings["intrusion_detection"].get(
            "area_of_interest"
        )
        if area_of_interest:
            # Using a local video file for testing
            video_path = "backend/test_video.mp4"
            engine.run_intrusion_detection(
                video_path=video_path, area_of_interest=area_of_interest
            )
            return {"message": "Intrusion detection analysis started"}

    return {"message": "No analysis configured for this camera"}


@app.put("/cameras/{camera_id}/settings", response_model=schemas.Camera)
def update_settings(
    camera_id: int, settings: schemas.CameraSettings, db: Session = Depends(get_db)
):
    db_camera = crud.update_camera_settings(
        db=db, camera_id=camera_id, settings=settings.settings
    )
    if db_camera is None:
        raise HTTPException(status_code=404, detail="Camera not found")
    return db_camera
