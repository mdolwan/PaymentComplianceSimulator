from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from typing import Dict, Any, Optional
from datetime import datetime
from app.services.flow_simulator import TransactionSimulator
from app.services.compliance_checker import ComplianceChecker
from app.services.pm_generator import PMGenerator

router = APIRouter()

# Instanciation unique des services métier pour optimiser les performances
simulator = TransactionSimulator()
checker = ComplianceChecker()
pm_generator = PMGenerator()

class SimulationRequest(BaseModel):
    scheme: str = Field(..., description="Schéma de paiement (CB, VISA, MC)")
    pan: str = Field(..., description="Primary Account Number (format numérique)")
    amount: float = Field(..., gt=0, description="Montant de la transaction")
    currency: str = Field("EUR", description="Devise ISO 4217")
    step: Optional[str] = Field("authorization", description="Étape cible: authorization, clearing, settlement")

class ComplianceRequest(BaseModel):
    transaction_id: str = Field(default_factory=lambda: f"TX-{datetime.utcnow().strftime('%Y%m%d%H%M%S')}")
    pan_masked: str = Field(..., description="PAN partiellement masqué pour l'audit")
    amount: float = Field(..., gt=0, description="Montant de la transaction")
    currency: str = Field("EUR", description="Devise ISO 4217")
    scheme: str = Field(..., description="Schéma de paiement utilisé")
    sca_authenticated: bool = Field(False, description="Statut de l'authentification forte (3DS/SCA)")
    cvv_stored: bool = Field(False, description="Indique si le CVV a été conservé (violation PCI-DSS)")

class SimulationResponse(BaseModel):
    transaction_id: str
    status: str
    scheme: str
    lifecycle_step: str
    compliance_check: Dict[str, Any]
    timestamp: datetime

@router.post("/simulate", response_model=SimulationResponse)
async def simulate_transaction(payload: SimulationRequest):
    """Simule le cycle de vie d'une transaction selon les règles du schéma sélectionné."""
    try:
        result = simulator.execute_lifecycle(
            scheme=payload.scheme,
            pan=payload.pan,
            amount=payload.amount,
            currency=payload.currency,
            target_step=payload.step
        )
        return SimulationResponse(**result)
    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erreur interne du simulateur de paiement")

@router.post("/compliance/check")
async def check_compliance(payload: ComplianceRequest):
    """Évalue la conformité PCI-DSS, 3DS et les règles schéma pour une transaction donnée."""
    try:
        report = checker.evaluate(payload.model_dump())
        return {"status": "success", "compliance_report": report}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Échec de l'évaluation de conformité")

@router.get("/pm/export")
async def export_pm_artifacts():
    """Génère et retourne les artefacts de gestion de projet (Backlog, Risques, Planning)."""
    try:
        artifacts = {
            "user_stories": pm_generator.generate_user_stories(),
            "risk_register": pm_generator.generate_risk_register(),
            "gantt_data": pm_generator.generate_gantt_data(),
            "generated_at": datetime.utcnow().isoformat()
        }
        return {"status": "success", "data": artifacts}
    except Exception as e:
        raise HTTPException(status_code=500, detail="Erreur lors de la génération des artefacts PM")

@router.get("/health")
async def health_check():
    """Vérification de l'état opérationnel du service."""
    return {"status": "operational", "service": "payment_simulator", "timestamp": datetime.utcnow().isoformat()}