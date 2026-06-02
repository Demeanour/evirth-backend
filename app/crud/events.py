"""import modules and features"""

import uuid
from db.databases import cb_event, cb
from models.models import event_doc

def create_event(data: dict):
    """This function creates an event"""
    event_id =  f"event_{uuid.uuid4()}"
    cb_event.insert(event_id, event_doc(data))
    return event_id

def get_event(event_id: str):
    """ This function gets an event by id """
    return cb_event.get(event_id).content_as[dict]

def get_all():
    sql_qury = "SELECT META().id, * FROM live_events"
    result = cb.scope("_default").query(sql_qury)
    documents = [row for row in result]
    print(documents)
    return documents

def update_event(event_id: str, data: dict):
    """ This function updates a function based on id """
    return cb_event.upsert(event_id, event_doc(data))

def delete_event(event_id: str):
    """ This function deletes an event """
    return cb_event.remove(event_id)
