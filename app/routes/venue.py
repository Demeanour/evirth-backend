from fastapi import APIRouter
from crud import venue

router = APIRouter(
    prefix="/venue",
    tags=["Venue"],
    responses={404: { " description ": "Not found"}}
)



@router.get("/", status_code=200)
def get_venues():
    pass 

@router.get('/{venue_id}', status_code=200)
def get_venue_by_Id(venue_id: str):
    return venue.get_venue(venue_id)

@router.post("/")
def create_venue(data: dict):
    """This function creates an event"""
    event_id =  f"event::{uuid.uuid4()}"
    cb_event.insert(event_id, event_doc(data))
    return event_id



@router.delete("/{venue_id}")
def delet_venue(venue_id):
    return cb_venue.remove