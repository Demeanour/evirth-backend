"""Import modules """
from fastapi import FastAPI, Response, status, Request
from fastapi.middleware.cors import CORSMiddleware
from routes import artist, event, follow, venue
from crud import events, follows
from utils.schemas import ArtistCreate, EventCreate, FollowCreate
import datetime

app = FastAPI(title="Evirth")

origins = [
    "http://192.168.1.:8000",
    "https://192.168.1.:8000",
    "http://localhost:8000",
    "https://localhost:8000",
    "http://0.0.0.0:8000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.on_event("startup")
async def startup_event():
    print('Server started :', datetime.datetime.now())

@app.on_event("shutdown")
async def shutdown_event():
    print('server Shutdown :', datetime.datetime.now())


## Add Routes to main.py
app.include_router(event.router)
app.include_router(artist.router)
app.include_router(follow.router)
app.include_router(venue.router)



@app.get("/")
def root():
    """Class representing a root link."""
    print("This one works")
    return {"message": "Running the app now"}





## Configure Clerk Authentication Middleware
##clerk_config = ClerkConfig(
##    jwks_url="https://faithful-cardinal-32.clerk.accounts.dev/.well-known/jwks.json"
##)P

#clerk_auth_gaurd = ClerkHTTPBearer(config=clerk_config)
