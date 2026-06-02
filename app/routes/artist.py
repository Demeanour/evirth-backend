from fastapi import APIRouter
from crud import artists
from utils.schemas import ArtistCreate

router = APIRouter(
    prefix="/artists",
    tags=["artists"],
    responses={404: { " description ": "Not found"}}
)

# Get all artists
@router.get("/")
def get_All():
    return artists.get_all()

# Get artitbyID
@router.get("/{artist_id}")
def get_artists(artits_id: str):
    """Function representing a Get Artist."""
    return artists.get_artist(artits_id)


# Post Request
@router.post("/artist")
def creat_artist(payload: ArtistCreate):
    """Function representing a creats artist."""
    return {"id": artists.create_artist(payload.dict())}
