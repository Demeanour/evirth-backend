import uuid
from db.databases import cb_venue
from models.models import venue_doc

def create_venue(data: dict):
    """This function deals with creating a new venue"""
    venue_id = f"venue_{uuid.uuid4()}"
    cb_venue.insert(venue_id, venue_doc(data))
    return venue_id


def get_venue(venue_id: str):
    return cb_venue.get(venue_id).content_as[dict]

def update_venue(venue_id, data: dict):
    return cb_venue.upsert(venue_id, data)

def delete_venue(venue_id):
    return venue.delet_venue(venue_id)