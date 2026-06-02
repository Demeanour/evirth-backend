from fastapi import APIRouter, Depends, status, HTTPException


router = APIRouter(
    tags=["Access"]
)

@router.post('/login')
def loginToken(request):
    """ This function is specific for generating an acees token for the user to access data """
    pass




