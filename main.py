from fastapi import FastAPI, Request  # <-- أضف Request هنا
from fastapi.templating import Jinja2Templates
from app.routes import api

app = FastAPI(
    title="Payment Compliance Simulator & Dashboard",
    description="Simulateur de flux de paiement et vérificateur de conformité monétique",
    version="1.0.0"
)

templates = Jinja2Templates(directory="templates")

app.include_router(api.router, prefix="/api/v1", tags=["Simulation & Conformité"])

@app.get("/")
async def root(request: Request):  # <-- حدد النوع Request هنا
    """Point d'entrée principal servant l'interface utilisateur."""
    return templates.TemplateResponse("index.html", {"request": request})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

    """
    cd PaymentComplianceSimulator
    """