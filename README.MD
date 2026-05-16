# 💳 Payment Compliance Simulator & Dashboard
Simulateur professionnel du cycle de vie des paiements (`Autorisation → Compensation → Dédouanement`) avec vérification de conformité en temps réel et génération automatisée d'artefacts de gestion de projet.
Conçu pour valider les règles des schémas CB/Visa/Mastercard, appliquer les contrôles PCI-DSS & 3DS v2, et exporter les livrables PM prêts pour Jira/Confluence.
Développé par **Mohammad OLWAN** – Expert en Monétique et Transactions Sécurisées

## 🚀 Fonctionnalités Clés
✅ **Simulation du Cycle de Vie** : Modélisation complète `Authorization → Clearing → Settlement` avec règles métier par schéma (seuils, horaires de coupure, délais de règlement).
🛡️ **Vérificateur de Conformité Temps Réel** : Validation automatique PCI-DSS (Req 3.4 masquage PAN), politique de non-stockage CVV, déclencheurs 3DS v2/SCA et limites opérationnelles.
📊 **Générateur d'Artefacts PM** : Production automatique de backlogs Agile, registres des risques (PMBOK/PRINCE2) et données de planning Gantt au format JSON/CSV.
🌐 **Tableau de Bord Interactif** : Interface web épurée + documentation Swagger/OpenAPI pour tests rapides et démonstrations clients.
⚡ **Architecture Légère** : Dépendances minimales, services FastAPI modulaires, gestion d'erreurs standardisée et prête pour la production.

## 🛠️ Technologies & Dépendances
| Bibliothèque | Rôle Technique | Contexte dans le Simulateur |
|---|---|---|
| `fastapi` | Framework web asynchrone pour API REST performantes et documentées (OpenAPI/Swagger) | Gère le routage, le parsing des payloads, la sérialisation JSON et la documentation technique interactive |
| `uvicorn[standard]` | Serveur ASGI haute performance basé sur `uvloop` et `httptools` | Moteur d'exécution, gestion des connexions concurrentes et support du rechargement à chaud (`--reload`) |
| `pydantic` | Validation de données et gestion des types via `BaseModel` | Vérification structurelle des requêtes entrantes, conversion de types et génération des schémas de réponse |
| `jinja2` | Moteur de templating pour HTML dynamique | Rendu de l'interface web (`templates/index.html`), injection des métadonnées et structuration de l'éditeur de simulation |

💡 **Note d'Architecture & Conformité** :
Ces dépendances ont été sélectionnées pour leur maturité industrielle, leur faible empreinte mémoire et leur compatibilité stricte avec les exigences des systèmes de paiement. L'application fonctionne entièrement en mode éphémère (in-memory) : aucune donnée sensible (`PAN`, `CVV`, `IBAN`) n'est persistée sur disque, alignant le projet avec les principes de *Scope Reduction* PCI-DSS et les bonnes pratiques DSP2/3DS v2.

## 📂 Structure du Projet
PaymentComplianceSimulator/
├── main.py # Point d'entrée FastAPI & configuration Uvicorn
├── requirements.txt # Dépendances Python minimales & production-grade
├── app/
│ ├── init.py
│ ├── routes/
│ │ ├── init.py
│ │ └── api.py # Endpoints REST & modèles Pydantic
│ └── services/
│ ├── init.py
│ ├── flow_simulator.py # Moteur de simulation & règles schémas
│ ├── compliance_checker.py# Validation PCI-DSS, 3DS & conformité
│ └── pm_generator.py # Génération d'artefacts PM (Backlog, Risques, Gantt)
└── templates/
└── index.html # Interface Web interactive (Simulation & Conformité)


## 👤 Profil & Contact
**Mohammad OLWAN**  
Expert en Monétique et Transactions Sécurisées | Consultant Monétique & Moyens de Paiement  
🎓 **ENSICAEN CAEN** (2024–2025) | 🎓 **Diplôme d'Ingénieur en Informatique** (Université d'Alep)  
📍 Paris, France | 📞 +33 6 59 01 60 27 | 📧 mohammadolwan75@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/olwanmohammad) | 🐙 [GitHub](https://github.com/mdolwan)  
💡 **Expertise Core** : `ISO 8583` • `ISO 20022` • `Nexo` • `EMV` • `PCI-DSS` • `3D-Secure v2` • `KYC/AML` • `Paiement Instantané` • `Détection de Fraude & IA` • `Business Analysis (SQL, Power BI, Python)`  
🛡️ **Atouts** : Logique & Rigueur • Curiosité & Veille Technologique • Esprit d'Équipe • Autonomie • Adaptabilité

📜 **Licence**  
Ce projet est open-source sous licence MIT. Conçu à des fins éducatives, de conseil et de portfolio professionnel. Toute utilisation commerciale nécessite une autorisation explicite.