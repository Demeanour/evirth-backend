from fastapi import APIRouter

router = APIRouter(
    prefix="/follow",
    tags=["Follow"],
    responses={404: { " description ": "Not found"}}
)



#  Follow Requests
## ===============
@router.put('/follow/{artist_id}')
def follow_artist(artist_id: str, user_id: str):
    return follows.follow_artist(artist_id, user_id)

# Get Request
@router.get("/followers/{artist_id}")
def get_followers(artist_id: str):
    """Function representing a get follower"""
    return artist_id


# Post Request
@router.post('/followers/{artist_id}')
def follow_artist(user_id: str, artist_id: str):
    """This function represent following an Artist"""
    return
