import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import auth, exam, exam_mgmt, examiner, predict, signs
from routes import extras
app = FastAPI(title="Sign Talk API")

allowed_origins = [
    origin.strip()
    for origin in os.environ.get("CORS_ORIGINS", "").split(",")
    if origin.strip()
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_origin_regex=r"http://(localhost|127\.0\.0\.1):\d+",
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
)

# each person adds their own routers here, one line each
app.include_router(signs.router)
app.include_router(predict.router)
app.include_router(exam.router)
app.include_router(auth.router)
app.include_router(examiner.router)
app.include_router(exam_mgmt.router)
app.include_router(extras.router)