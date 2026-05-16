from dataclasses import dataclass, field
from typing import Dict, Any
import uuid
import re
from datetime import datetime

# Énumération implicite via dictionnaire de règles métier par schéma
SCHEME_RULES: Dict[str, Dict[str, Any]] = {
    "CB": {
        "max_auth_amount": 5000.0,
        "requires_3ds_threshold": 30.0,
        "clearing_cut_off": "18:00",
        "settlement_delay_days": 1
    },
    "VISA": {
        "max_auth_amount": 10000.0,
        "requires_3ds_threshold": 50.0,
        "clearing_cut_off": "20:00",
        "settlement_delay_days": 2
    },
    "MC": {
        "max_auth_amount": 8000.0,
        "requires_3ds_threshold": 40.0,
        "clearing_cut_off": "19:00",
        "settlement_delay_days": 1
    }
}

# Modèle de données représentant une transaction monétique
@dataclass
class PaymentTransaction:
    transaction_id: str
    scheme: str
    pan_masked: str
    amount: float
    currency: str
    lifecycle_step: str = "authorization"
    status: str = "pending"
    compliance_results: Dict[str, bool] = field(default_factory=dict)
    timestamp: datetime = field(default_factory=datetime.utcnow)

class TransactionSimulator:
    """
    Simulateur principal du cycle de vie des transactions.
    Implémente les étapes : Autorisation, Compensation (Clearing), Dédouanement (Settlement).
    Applique des règles spécifiques selon le schéma (CB, Visa, Mastercard).
    """

    def execute_lifecycle(self, scheme: str, pan: str, amount: float, currency: str, target_step: str) -> Dict[str, Any]:
        """
        Orchestrer l'exécution du cycle de vie jusqu'à l'étape cible.
        Retourne un dictionnaire sérialisable contenant l'état complet de la transaction.
        """
        # Validation initiale des paramètres d'entrée
        self._validate_scheme(scheme)
        self._validate_pan(pan)

        # Masquage du PAN conforme aux exigences PCI-DSS
        pan_masked = self._mask_pan(pan)

        # Initialisation de l'objet transaction avec identifiant unique
        transaction = PaymentTransaction(
            transaction_id=str(uuid.uuid4()),
            scheme=scheme.upper(),
            pan_masked=pan_masked,
            amount=amount,
            currency=currency.upper(),
            lifecycle_step=target_step
        )

        # Exécution séquentielle des phases monétiques jusqu'à l'étape demandée
        steps = ["authorization", "clearing", "settlement"]
        target_idx = steps.index(target_step) if target_step in steps else 0

        for idx in range(target_idx + 1):
            step_name = steps[idx]
            if step_name == "authorization":
                self._process_authorization(transaction)
            elif step_name == "clearing":
                self._process_clearing(transaction)
            elif step_name == "settlement":
                self._process_settlement(transaction)

        # Conversion en dictionnaire pour la réponse API standardisée
        return {
            "transaction_id": transaction.transaction_id,
            "status": transaction.status,
            "scheme": transaction.scheme,
            "lifecycle_step": transaction.lifecycle_step,
            "compliance_check": transaction.compliance_results,
            "timestamp": transaction.timestamp
        }

    def _process_authorization(self, tx: PaymentTransaction) -> None:
        """
        Phase d'autorisation : Vérification des fonds, application des seuils 3D-Secure,
        et validation des règles de fraude basiques.
        """
        rules = SCHEME_RULES[tx.scheme]

        # Vérification du montant plafond imposé par le schéma
        if tx.amount > rules["max_auth_amount"]:
            tx.status = "declined"
            tx.compliance_results["amount_limit_check"] = False
            raise ValueError(f"Montant supérieur au plafond autorisé ({rules['max_auth_amount']} {tx.currency})")

        # Application de la règle 3D-Secure selon le seuil du schéma
        requires_3ds = tx.amount >= rules["requires_3ds_threshold"]
        tx.compliance_results["3ds_enforced"] = requires_3ds

        # Simulation d'une autorisation réussie par l'acquéreur/émetteur
        tx.status = "authorized"
        tx.lifecycle_step = "authorization"
        tx.compliance_results["authorization_success"] = True

    def _process_clearing(self, tx: PaymentTransaction) -> None:
        """
        Phase de compensation (Clearing) : Regroupement des transactions,
        génération des fichiers d'échange et vérification des formats standards.
        """
        if tx.status != "authorized":
            raise ValueError("La transaction doit être autorisée avant la compensation.")

        # Simulation du regroupement et de la vérification de format ISO
        tx.compliance_results["clearing_format_valid"] = True
        tx.compliance_results["iso20022_compliance"] = True
        tx.status = "cleared"
        tx.lifecycle_step = "clearing"

    def _process_settlement(self, tx: PaymentTransaction) -> None:
        """
        Phase de dédouanement (Settlement) : Transfert des fonds entre banques,
        application des commissions et clôture comptable.
        """
        if tx.status != "cleared":
            raise ValueError("La transaction doit être compensée avant le dédouanement.")

        # Simulation du transfert interbancaire et de la clôture
        tx.compliance_results["funds_transfer_success"] = True
        tx.compliance_results["settlement_complete"] = True
        tx.status = "settled"
        tx.lifecycle_step = "settlement"

    def _validate_scheme(self, scheme: str) -> None:
        """Vérifie que le schéma de paiement est supporté par le simulateur."""
        if scheme.upper() not in SCHEME_RULES:
            raise ValueError(f"Schéma non supporté : {scheme}. Utilisez CB, VISA ou MC.")

    def _validate_pan(self, pan: str) -> None:
        """Valide le format du numéro de carte (PAN) selon les standards monétiques."""
        if not re.match(r"^\d{13,19}$", pan):
            raise ValueError("Format PAN invalide. Doit contenir entre 13 et 19 chiffres.")

    def _mask_pan(self, pan: str) -> str:
        """
        Applique le masquage PCI-DSS : conserve les 6 premiers et 4 derniers chiffres,
        remplace le reste par des astérisques pour l'affichage sécurisé.
        """
        if len(pan) <= 10:
            return pan[:2] + "****" + pan[-2:]
        return pan[:6] + "****" + pan[-4:]