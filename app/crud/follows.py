
""" Import packages """
from db.databases import cb_artists, cb_event

def follow_artist(artist_id: str, follower_id: str):
    artist = cb_coll.get(artist_id).content_as[dict]
    artist["followers"].append(follower_id)
    cb_artists.upsert(artist_id, artist)
    
def unfollow_artist(artist_id: str, follower_id: str):
    artist = cb_coll.get(artist_id).content_as[dict]
    artist["followers"].remove(follower_id)
    cb_artists.upsert(artist_id, artist)
    
def get_followers(artist_id: str):
    return cb_artists.get(artist_id).content_as[dict]
