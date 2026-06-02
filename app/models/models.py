from datetime import datetime

def event_doc(data: dict):
    if isinstance(data["start_time"], datetime):
        data["start_time"] = data["start_time"].isoformat()
    if isinstance(data["last_updated"], datetime):
        data["last_updated"] = data["last_updated"].isoformat()
    return {
        "type": "event",
        "created_at": datetime.utcnow().isoformat(),
        **data
    }
    
def artist_doc(data: dict):
    return {
        "type": "artist",
        "followers": [],
        "created_at": datetime.utcnow().isoformat(),
        **data
    }
    
def venue_doc(data: dict):
    return {
        "type": "venue",
        "followers": [],
        "member since": datetime.utcnow().isoformat()
        **data
    }