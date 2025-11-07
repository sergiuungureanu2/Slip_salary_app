from fastapi import FastAPI
from app.routes import base
from app.database import engine, Base
from app import models
from app.routes import reports,base
from app.routes import email_reports
from app.routes import Pdf_report
from app.routes import email_pdf
from app.routes import auth

app = FastAPI(title="Slip Salary App")

Base.metadata.create_all(bind=engine)

app.include_router(base.router)
app.include_router(reports.router)
app.include_router(email_reports.router) 
app.include_router(Pdf_report.router)
app.include_router(email_pdf.router)
app.include_router(auth.router) 

@app.get("/")
def read_root():
    return {"message": "Hello, world!"}
