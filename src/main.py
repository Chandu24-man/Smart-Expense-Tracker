from fastapi import FastAPI
import uvicorn

from src.routes import router as expense_router

app = FastAPI(
    title="Smart Expense Tracker API",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    description="A FastAPI REST API for managing and tracking personal expenses."
)

# Include the expense router
app.include_router(expense_router)


@app.get("/", tags=["Health"])
def root():
    """
    Root endpoint welcome message and API reference link.
    """
    return {
        "message": "Welcome to the Smart Expense Tracker API",
        "version": "1.0.0",
        "docs": "/docs"
    }


if __name__ == "__main__":
    uvicorn.run("src.main:app", host="127.0.0.1", port=8000, reload=True)
