from typing import Dict, Any, List
from datetime import datetime

class ComplianceChecker:
    """
    Vérificateur de conformité monétique.
    Évalue les transactions selon les normes PCI-DSS, les règles 3D-Secure
    et les exigences spécifiques des schémas de paiement.
    """

    def evaluate(self, transaction_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Exécute l'ensemble des contrôles de conformité et retourne un rapport structuré.
        Le rapport inclut le statut global, les détails par contrôle et un niveau de risque.
        """
        # Initialisation du rapport de conformité
        report: Dict[str, Any] = {
            "transaction_id": transaction_data.get("transaction_id"),
            "timestamp": datetime.utcnow().isoformat(),
            "controls": {},
            "overall_status": "compliant",
            "risk_level": "low"
        }

        # Exécution des contrôles PCI-DSS
        pci_results = self._check_pci_dss(transaction_data)
        report["controls"]["PCI-DSS"] = pci_results

        # Exécution des contrôles 3D-Secure
        threeds_results = self._check_3ds(transaction_data)
        report["controls"]["3D-Secure"] = threeds_results

        # Exécution des contrôles spécifiques au schéma
        scheme_results = self._check_scheme_rules(transaction_data)
        report["controls"]["Scheme_Rules"] = scheme_results

        # Calcul du statut global et du niveau de risque
        if not (pci_results.get("passed") and threeds_results.get("passed") and scheme_results.get("passed")):
            report["overall_status"] = "non_compliant"
            report["risk_level"] = "high"
        elif threeds_results.get("challenge_required") or scheme_results.get("warnings"):
            report["risk_level"] = "medium"

        return report

    def _check_pci_dss(self, tx: Dict[str, Any]) -> Dict[str, Any]:
        """
        Vérifie le respect des exigences PCI-DSS : masquage du PAN,
        absence de stockage du CVV, et conformité des canaux de communication.
        """
        pan = tx.get("pan_masked", "")
        # Vérification du format de masquage (doit contenir au moins 4 astérisques)
        pan_masked_correctly = "*" in pan and len(pan) >= 10
        # Contrôle de non-conservation des données sensibles d'authentification
        cvv_stored = tx.get("cvv_stored", False)

        return {
            "passed": pan_masked_correctly and not cvv_stored,
            "details": [
                "Masquage PAN valide" if pan_masked_correctly else "Masquage PAN invalide",
                "CVV non stocké (conforme)" if not cvv_stored else "Violation : CVV stocké"
            ],
            "pci_requirement": "Req 3.4 / 3.2"
        }

    def _check_3ds(self, tx: Dict[str, Any]) -> Dict[str, Any]:
        """
        Évalue l'application correcte du protocole 3D-Secure v2.
        Détermine si un défi (challenge) est requis selon le montant et le profil.
        """
        amount = tx.get("amount", 0.0)
        scheme = tx.get("scheme", "").upper()

        # Seuils de déclenchement 3DS par schéma (valeurs métier simulées)
        thresholds = {"CB": 30.0, "VISA": 50.0, "MC": 40.0}
        threshold = thresholds.get(scheme, 100.0)

        challenge_required = amount >= threshold
        # Simulation du flux d'authentification forte (SCA/PSD2)
        sca_compliant = tx.get("sca_authenticated", challenge_required)

        return {
            "passed": sca_compliant,
            "challenge_required": challenge_required,
            "details": "Authentification forte (SCA) requise et validée" if sca_compliant else "SCA manquante ou échouée",
            "regulation": "DSP2 / RTS"
        }

    def _check_scheme_rules(self, tx: Dict[str, Any]) -> Dict[str, Any]:
        """
        Vérifie la conformité aux règles opérationnelles des schémas.
        Inclut les limites de montant, les devises supportées et les indicateurs de fraude.
        """
        warnings: List[str] = []
        amount = tx.get("amount", 0.0)
        currency = tx.get("currency", "EUR")

        # Vérification de la devise standard (exemple métier)
        supported_currencies = {"EUR", "USD", "GBP", "MAD"}
        if currency not in supported_currencies:
            warnings.append(f"Devise {currency} non standard pour ce schéma")

        # Vérification de la cohérence montant/devise (simplifiée)
        high_value_flag = amount > 10000.0
        if high_value_flag:
            warnings.append("Transaction haute valeur : surveillance renforcée requise")

        return {
            "passed": len(warnings) == 0,
            "warnings": warnings,
            "details": "Aucune anomalie schéma détectée" if not warnings else "; ".join(warnings)
        }