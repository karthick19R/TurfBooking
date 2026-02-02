from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from turfbooking.router.user_router import router as user_router
from turfbooking.router.turf_router import router as turf_router
from turfbooking.router.turf_booking_router import router as slot_router
from turfbooking.router.admin_router import router as admin_router
from turfbooking.middleware.logger import logger_middleware

app = FastAPI(title ="TurfBooking")

origin= [
    "http://localhost:8080"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins = origin,
    allow_methods=["*"],
    allow_credentials = True,
    allow_headers = ["*"]

)
app.middleware("http")(logger_middleware)


app.include_router(user_router)
app.include_router(turf_router)
app.include_router(slot_router)
app.include_router(admin_router)

