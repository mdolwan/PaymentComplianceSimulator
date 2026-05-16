from typing import Dict, Any, List
from datetime import datetime, timedelta

class PMGenerator:
    """
    Générateur d'artefacts de gestion de projet (PM).
    Produit des User Stories, un Risk Register et des données de planning Gantt
    formatés pour l'export vers Jira, Confluence ou Excel.
    """

    def generate_user_stories(self, project_scope: str = "payment_simulator") -> List[Dict[str, Any]]:
        """
        Génère un backlog structuré de User Stories au format standard agile.
        Chaque story inclut un identifiant, un titre, une description et des critères d'acceptation.
        """
        return [
            {
                "issue_key": "PS-001",
                "type": "User Story",
                "title": "Simulation d'autorisation de paiement",
                "description": "En tant qu'acquéreur, je veux simuler une demande d'autorisation pour valider les flux vers l'émetteur.",
                "acceptance_criteria": "Le flux retourne un code réponse ISO 8583, respecte le timeout et logue la transaction.",
                "priority": "High",
                "labels": ["simulation", "iso8583", "backend"]
            },
            {
                "issue_key": "PS-002",
                "type": "User Story",
                "title": "Vérification de conformité PCI-DSS",
                "description": "En tant qu'auditeur sécurité, je veux qu'un masque PCI-DSS soit appliqué automatiquement sur les PAN.",
                "acceptance_criteria": "Aucun PAN complet n'est exposé dans les logs ou les réponses API.",
                "priority": "Critical",
                "labels": ["compliance", "pci-dss", "security"]
            },
            {
                "issue_key": "PS-003",
                "type": "User Story",
                "title": "Gestion des règles 3D-Secure par schéma",
                "description": "En tant qu'opérateur monétique, je veux que le moteur applique les seuils 3DS spécifiques à CB, Visa et MC.",
                "acceptance_criteria": "Les transactions supérieures au seuil déclenchent un flag 'challenge_required'.",
                "priority": "High",
                "labels": ["3ds", "scheme-rules", "business-logic"]
            },
            {
                "issue_key": "PS-004",
                "type": "Technical Task",
                "title": "Export des artefacts PM vers Excel/CSV",
                "description": "En tant que chef de projet, je veux exporter le registre des risques et le planning Gantt.",
                "acceptance_criteria": "Les fichiers générés sont compatibles avec MS Excel et Jira Import.",
                "priority": "Medium",
                "labels": ["tooling", "pm-artifacts"]
            }
        ]

    def generate_risk_register(self) -> List[Dict[str, Any]]:
        """
        Génère un registre des risques projet conforme aux standards PMBOK/PRINCE2.
        Inclut l'évaluation Probabilité/Impact et les plans d'atténuation.
        """
        return [
            {
                "risk_id": "R-01",
                "category": "Sécurité / Conformité",
                "description": "Non-conformité aux exigences PCI-DSS lors du traitement des données de carte.",
                "probability": "Low",
                "impact": "Critical",
                "risk_score": "Medium-High",
                "mitigation_plan": "Implémenter le masquage côté serveur, chiffrer les flux TLS 1.3+, auditer régulièrement les logs.",
                "owner": "Security Lead"
            },
            {
                "risk_id": "R-02",
                "category": "Technique / Performance",
                "description": "Latence excessive lors des appels 3D-Secure v2 impactant l'UX client.",
                "probability": "Medium",
                "impact": "High",
                "risk_score": "High",
                "mitigation_plan": "Mettre en place un fallback vers l'authentification frictionless, optimiser les timeouts réseau.",
                "owner": "Backend Developer"
            },
            {
                "risk_id": "R-03",
                "category": "Métier / Réglementaire",
                "description": "Modification imprévue des règles de compensation (Clearing) par un schéma de paiement.",
                "probability": "Low",
                "impact": "Medium",
                "risk_score": "Low-Medium",
                "mitigation_plan": "Configurer les règles métier dans un fichier externe (JSON/YAML) pour mise à jour sans déploiement.",
                "owner": "Business Analyst"
            }
        ]

    def generate_gantt_data(self) -> List[Dict[str, Any]]:
        """
        Génère les données de planning sous forme de phases structurées.
        Compatible avec l'importation dans les outils de gestion de projet (MS Project, Jira Advanced Roadmaps).
        """
        # Dates de référence simulées à partir de la date actuelle
        base_date = datetime.utcnow()
        phases = [
            {"phase": "Conception & Spécifications", "start_offset": 0, "duration_days": 10, "dependencies": []},
            {"phase": "Développement Backend (FastAPI)", "start_offset": 10, "duration_days": 15, "dependencies": ["Conception & Spécifications"]},
            {"phase": "Intégration Contrôles PCI-DSS & 3DS", "start_offset": 20, "duration_days": 10, "dependencies": ["Développement Backend (FastAPI)"]},
            {"phase": "Tests & Validation Métier", "start_offset": 30, "duration_days": 8, "dependencies": ["Intégration Contrôles PCI-DSS & 3DS"]},
            {"phase": "Déploiement & Documentation", "start_offset": 38, "duration_days": 5, "dependencies": ["Tests & Validation Métier"]}
        ]

        gantt_tasks = []
        for idx, phase in enumerate(phases):
            start_date = base_date + timedelta(days=phase["start_offset"])
            end_date = start_date + timedelta(days=phase["duration_days"])
            gantt_tasks.append({
                "task_id": f"T-{idx+1:03d}",
                "summary": phase["phase"],
                "start_date": start_date.strftime("%Y-%m-%d"),
                "end_date": end_date.strftime("%Y-%m-%d"),
                "duration_days": phase["duration_days"],
                "predecessors": ", ".join(phase["dependencies"]) if phase["dependencies"] else None,
                "status": "Planned"
            })
        return gantt_tasks