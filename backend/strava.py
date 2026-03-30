from fastapi import APIRouter
import requests

router = APIRouter()

CLIENT_ID = "YOUR_CLIENT_ID"
CLIENT_SECRET = "YOUR_CLIENT_SECRET"
REDIRECT_URI = "http://localhost:8000/strava/callback"


@router.get("/login")
def strava_login():
    return {
        "url": f"https://www.strava.com/oauth/authorize?client_id={CLIENT_ID}&response_type=code&redirect_uri={REDIRECT_URI}&scope=activity:read"
    }


@router.get("/callback")
def strava_callback(code: str):
    response = requests.post("https://www.strava.com/oauth/token", data={
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "code": code,
        "grant_type": "authorization_code"
    })

    return response.json()


@router.get("/activities")
def get_activities(token: str):
    headers = {"Authorization": f"Bearer {token}"}

    res = requests.get(
        "https://www.strava.com/api/v3/athlete/activities",
        headers=headers
    )

    return res.json()