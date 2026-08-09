from fastapi import FastAPI

from api.routes.extraction import router


app = FastAPI()

app.include_router(router)