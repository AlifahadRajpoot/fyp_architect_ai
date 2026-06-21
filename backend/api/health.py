from fastapi import APIRouter

health_router = APIRouter()

@health_router.get("/")
async def health_check():
    try:

        return {
            "message": "Server is running",
            "status": "success",
            "data": None
        }

    except Exception as e:
        return {
            "message": str(e),
            "status": "error",
            "data": None
        }