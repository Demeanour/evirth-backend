import uuid 
from models.models import artist_doc
from db.databases import cb_artists, cb

def create_artist(data: dict):
    artist_id = f"artist::{uuid.uuid4()}"
    cb_artists.insert(artist_id, artist_doc(data))
    return artist_id

def get_artist(artist_id: str):
    return cb_artists.get(artist_id).content_as[dict]

def get_all():
    sql_qury = "SELECT * FROM artists"
    result = cb.scope("_default").query(sql_qury)
    documents = [row for row in result]
    print(documents)
    return documents

def update_artist(artist_id: str, data: dict):
    cb_artists.upsert(artist_id, data)

def delete_artist(artist_id: str):
    return cb_artists.remove(artist_id)
