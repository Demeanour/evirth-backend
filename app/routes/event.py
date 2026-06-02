from fastapi import APIRouter, status
from utils.schemas import EventCreate, EventUpdate
from crud import events
from models.models import event_doc


router = APIRouter(
    prefix="/events",
    tags=["Events"],
    responses={404: { " description ": "Not found"}}
)


# GET Requests

@router.get("/", status_code=200)
def get_event():
    return events.get_all()
    """ This function get all the events """


@router.get("/{event_id}", status_code=200)
def get_eventByID(event_id: str):
    """Function representing a get event ."""
    if not event_id:
        response.status_code=status.HTTP_404_NOT_FOUND
        return {'detail': f"event with id {event_id} was not found"}
    return events.get_event(event_id)



## POST Requests

@router.post("/")
def create_event(payload: EventCreate):
    """Function representing a create event ."""
    return {"id": events.create_event(payload.dict())}

@router.put("/{event_id}", status_code=200)
def update_event(event_id: str, payload: EventUpdate):
    if not event_id:
        response.status_code=status.HTTP_422_UNPROCESSABLE_ENTITY
        return {"detail": f"event with ID {event_id} does not exist"}
    return events.update_event(event_id, payload.dict())

@router.delete("/{event_id}")
def delete_event(event_id: str):
    return events.delete_event(event_id)
