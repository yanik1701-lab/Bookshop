from fastapi import FastAPI
import uvicorn
from routes.orders import order_router, book_router, review_router
from routes.authors import application_router
from routes.sales import sale_router
from routes.reports import report_router
from routes.users import user_router
from database.connection import create_db_and_tables

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(order_router)
app.include_router(book_router)
app.include_router(review_router)
app.include_router(application_router)
app.include_router(sale_router)
app.include_router(report_router)
app.include_router(user_router)

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8080, reload=True)
