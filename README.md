<p align="center">
  <img src="https://img.shields.io/badge/Clinical%20Guardian-CDSS-0d9488?style=for-the-badge&logo=heart-pulse&logoColor=white" alt="Clinical Guardian" />
</p>

<h1 align="center">Clinical Guardian — Clinical Decision Support System</h1>

<p align="center">
  A real-time, AI-powered Clinical Decision Support System (CDSS) for patient monitoring,
  sepsis detection, drug-interaction checking, and clinical workflow optimization.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Next.js-14.1-black?logo=next.js" alt="Next.js" />
  <img src="https://img.shields.io/badge/FastAPI-0.109-009688?logo=fastapi" alt="FastAPI" />
  <img src="https://img.shields.io/badge/MongoDB-Atlas-47A248?logo=mongodb" alt="MongoDB" />
  <img src="https://img.shields.io/badge/TypeScript-5.3-3178C6?logo=typescript" alt="TypeScript" />
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?logo=python" alt="Python" />
  <img src="https://img.shields.io/badge/Tailwind_CSS-3.4-06B6D4?logo=tailwindcss" alt="Tailwind" />
  <img src="https://img.shields.io/badge/License-MIT-yellow?style=flat" alt="License" />
</p>

---

## Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Architecture](#architecture)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Backend Setup](#backend-setup)
  - [Frontend Setup](#frontend-setup)
  - [Seed Demo Data](#seed-demo-data)
- [API Reference](#api-reference)
- [Clinical Rule Engine](#clinical-rule-engine)
- [Healthcare Interoperability](#healthcare-interoperability)
- [Frontend Pages](#frontend-pages)
- [Data Models](#data-models)
- [Environment Variables](#environment-variables)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

**Clinical Guardian** is a full-stack Clinical Decision Support System designed for hospital environments. It continuously monitors patient vitals, evaluates clinical rules in real time, detects early signs of sepsis, checks drug interactions before prescriptions are finalized, and surfaces actionable recommendations to clinicians — all through an intuitive, dark-themed dashboard.

The system ingests data from standard healthcare formats (HL7 v2.x and FHIR R4), processes it through a multi-layered rule engine, and delivers prioritized clinical alerts to care teams at the point of care.

---

## Key Features

| Category | Capabilities |
|---|---|
| **Patient Monitoring** | Real-time vital signs tracking, trend analysis, historical charting (1–168 h) |
| **Sepsis Detection** | qSOFA scoring, SIRS criteria, Sepsis-3 evaluation, biomarker analysis (lactate, procalcitonin, CRP) |
| **Drug Safety** | Automated drug-drug interaction checks, allergy cross-reactivity screening, pre-prescribe safety validation |
| **Lab Intelligence** | Panic-value detection, reference-range evaluation, longitudinal lab trending |
| **Risk Radar** | 7-dimensional risk profiling — sepsis, cardiac, fall, readmission, medication, infection, deterioration |
| **Clinical Alerts** | Severity-tiered alerts (critical / high / medium / low) with acknowledgement and resolution workflows |
| **Recommendations** | Evidence-based clinical recommendations with priority rankings and review tracking |
| **Workflow Optimization** | Hospital metrics dashboard, clinical decision timeline, workflow event tracking |
| **Interoperability** | HL7 v2.x message parsing, FHIR R4 resource conversion, LOINC code mapping |
| **Background Monitoring** | Async event engine periodically evaluates all active patients against the rule engine |

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                        Frontend (Next.js)                       │
│   Dashboard · Patients · Vitals · Meds · Labs · Alerts · ...   │
│                    Tailwind CSS · Recharts                      │
└──────────────────────────┬──────────────────────────────────────┘
                           │  REST API (Axios)
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Backend (FastAPI)                           │
│  ┌──────────┐  ┌──────────────┐  ┌───────────────────────────┐  │
│  │ API Layer│  │  Services    │  │  Rule Engine               │  │
│  │ (Routes) │──│ (Business    │──│  · Vital Rules             │  │
│  │          │  │  Logic)      │  │  · Sepsis Detection        │  │
│  └──────────┘  └──────────────┘  │  · Medication Safety       │  │
│                                  │  · Lab Rules               │  │
│  ┌──────────────────────┐        │  · Risk Calculator         │  │
│  │  Event Monitor       │────────│                            │  │
│  │  (Background Loop)   │        └───────────────────────────┘  │
│  └──────────────────────┘                                       │
└──────────────────────────┬──────────────────────────────────────┘
                           │  Motor (Async Driver)
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                     MongoDB Atlas (Cloud)                        │
│  patients · vitals · medications · lab_results · alerts         │
│  recommendations · clinical_timeline · workflow_events          │
└─────────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────────┐
│                   Adapters (Interoperability)                    │
│  HL7 v2.x Parser  ·  FHIR R4 Converter  ·  Data Converter     │
└─────────────────────────────────────────────────────────────────┘
```

---

## Tech Stack

| Layer | Technology | Version |
|---|---|---|
| **Frontend Framework** | Next.js (React) | 14.1.0 |
| **UI Styling** | Tailwind CSS | 3.4.1 |
| **Language (Frontend)** | TypeScript | 5.3.3 |
| **Charts** | Recharts | 2.10.4 |
| **Icons** | Lucide React | 0.312.0 |
| **HTTP Client** | Axios | 1.6.5 |
| **Backend Framework** | FastAPI | 0.109.0 |
| **Language (Backend)** | Python | 3.12 |
| **ASGI Server** | Uvicorn | 0.27.0 |
| **Database** | MongoDB Atlas | — |
| **Async DB Driver** | Motor | 3.3.2 |
| **Authentication** | JWT (python-jose) | 3.3.0 |
| **Task Queue** | Celery + Redis | 5.3.6 |
| **HL7 Parsing** | hl7 | 0.4.5 |
| **FHIR Resources** | fhir.resources | ≥ 6.0.0 |
| **ML / Numerical** | NumPy, scikit-learn | 1.26 / 1.4 |

---

## Project Structure

```
clinical-guardian/
├── backend/
│   ├── app/
│   │   ├── api/                    # REST API route handlers
│   │   │   ├── patients.py         #   Patient CRUD & summaries
│   │   │   ├── vitals.py           #   Vital signs recording & trends
│   │   │   ├── medications.py      #   Prescriptions & safety checks
│   │   │   ├── labs.py             #   Lab results & reference ranges
│   │   │   ├── alerts.py           #   Alerts & recommendations
│   │   │   ├── workflow.py         #   Workflow events, timeline, metrics
│   │   │   ├── dashboard.py        #   Dashboard overview endpoints
│   │   │   └── seed.py             #   Demo data seeding
│   │   ├── core/
│   │   │   ├── config.py           # App settings (Pydantic BaseSettings)
│   │   │   └── database.py         # MongoDB connection & collections
│   │   ├── models/                 # Pydantic data models
│   │   │   ├── patient.py
│   │   │   ├── vitals.py
│   │   │   ├── medication.py
│   │   │   ├── lab_results.py
│   │   │   ├── alert.py
│   │   │   ├── recommendation.py
│   │   │   └── workflow.py
│   │   ├── services/               # Business logic layer
│   │   │   ├── patient_service.py
│   │   │   ├── vitals_service.py
│   │   │   ├── medication_service.py
│   │   │   ├── lab_service.py
│   │   │   ├── alert_service.py
│   │   │   └── workflow_service.py
│   │   ├── rule_engine/            # Clinical decision rules
│   │   │   ├── engine.py           #   Master rule orchestrator
│   │   │   ├── vital_rules.py      #   Vital sign thresholds
│   │   │   ├── sepsis_rules.py     #   qSOFA, SIRS, Sepsis-3
│   │   │   ├── medication_rules.py #   Drug interactions & allergies
│   │   │   ├── lab_rules.py        #   Panic values & abnormals
│   │   │   └── risk_calculator.py  #   7-axis risk radar scoring
│   │   ├── monitoring/
│   │   │   └── event_engine.py     # Background patient evaluator
│   │   ├── utils/                  # Backend utilities
│   │   └── main.py                 # FastAPI application entry point
│   ├── migrations/                 # Database migration scripts
│   ├── tests/                      # Backend test suite
│   ├── requirements.txt
│   ├── .env                        # Environment configuration
│   └── venv/                       # Python virtual environment
│
├── frontend/
│   ├── components/                 # Reusable React components
│   │   ├── AlertsPanel.tsx
│   │   ├── ClinicalTimeline.tsx
│   │   ├── Layout.tsx
│   │   ├── MedicationSafetyPanel.tsx
│   │   ├── PatientOverviewPanel.tsx
│   │   ├── RecommendationPanel.tsx
│   │   ├── RiskRadarChart.tsx
│   │   ├── SepsisAlert.tsx
│   │   ├── Sidebar.tsx
│   │   ├── TopBar.tsx
│   │   ├── VitalsDisplay.tsx
│   │   └── WorkflowMonitor.tsx
│   ├── pages/                      # Next.js pages (file-based routing)
│   │   ├── index.tsx               #   Dashboard
│   │   ├── alerts.tsx
│   │   ├── vitals.tsx
│   │   ├── medications.tsx
│   │   ├── labs.tsx
│   │   ├── recommendations.tsx
│   │   ├── timeline.tsx
│   │   ├── workflow.tsx
│   │   └── patients/
│   │       ├── index.tsx           #   Patient list
│   │       └── [id].tsx            #   Patient detail view
│   ├── context/                    # React Context providers
│   ├── hooks/                      # Custom React hooks
│   ├── types/
│   │   └── clinical.ts            # TypeScript type definitions
│   ├── utils/
│   │   ├── api.ts                 # Axios API client
│   │   ├── helpers.ts             # UI helper functions
│   │   └── dummyData.ts           # Hardcoded fallback data
│   ├── styles/                    # Global CSS & Tailwind config
│   ├── public/                    # Static assets
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.ts
│   ├── postcss.config.js
│   └── next.config.js
│
├── adapters/
│   ├── hl7_fhir/
│   │   ├── fhir_converter.py      # FHIR R4 → internal format
│   │   └── hl7_parser.py          # HL7 v2.x → internal format
│   ├── data_converters/
│   │   └── converter.py           # Unified conversion adapter
│   └── integration_tests/
│
├── shared/
│   ├── constants/
│   │   └── clinical_constants.py   # Clinical enums & ranges
│   ├── schemas/
│   │   └── api_schemas.py          # Standardized API response format
│   ├── validators/
│   │   └── clinical_validators.py  # MRN, vitals, DOB validation
│   └── utils/
│       └── helpers.py              # Shared utility functions
│
├── deployment/                     # Deployment configurations
├── docs/                           # Documentation
└── README.md
```

---

## Getting Started

### Prerequisites

| Dependency | Minimum Version |
|---|---|
| **Node.js** | 18.x |
| **npm** | 9.x |
| **Python** | 3.10+ |
| **MongoDB Atlas** | Free tier (M0) or above |

### Backend Setup

```bash
# 1. Navigate to backend
cd clinical-guardian/backend

# 2. Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate        # Linux / macOS
# venv\Scripts\activate          # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env with your MongoDB Atlas connection string (see Environment Variables)

# 5. Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at **http://localhost:8000** with interactive docs at:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

### Frontend Setup

```bash
# 1. Navigate to frontend
cd clinical-guardian/frontend

# 2. Install dependencies
npm install

# 3. Start the development server
npm run dev
```

The application will be available at **http://localhost:3000**.

### Seed Demo Data

Once both servers are running, populate the database with realistic clinical data:

```bash
curl -X POST http://localhost:8000/api/v1/seed/demo-data
```

This creates **5 demo patients** with complete clinical profiles including vitals history, medications, lab results, alerts, recommendations, and timeline entries.

> **Note:** The frontend includes hardcoded fallback data for all pages, so the UI will display realistic content even without seeding the database.

---

## API Reference

All endpoints are prefixed with `/api/v1`.

### Patients

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/patients/` | Register a new patient |
| `GET` | `/patients/` | List patients (query: `status`, `department`, `skip`, `limit`) |
| `GET` | `/patients/{patient_id}` | Get patient by MRN |
| `GET` | `/patients/{patient_id}/summary` | Get patient summary with latest vitals |
| `GET` | `/patients/{patient_id}/full` | Get complete patient record |
| `PUT` | `/patients/{patient_id}` | Update patient information |
| `DELETE` | `/patients/{patient_id}` | Remove patient |

### Vital Signs

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/vitals/` | Record vitals (auto-triggers rule engine evaluation) |
| `GET` | `/vitals/{patient_id}/latest` | Get most recent vital signs |
| `GET` | `/vitals/{patient_id}/history` | Get vitals history (query: `hours`, 1–168) |
| `GET` | `/vitals/{patient_id}/trends/{vital_type}` | Get trend data for a specific vital |

### Medications

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/medications/prescribe` | Prescribe medication (auto drug-interaction check) |
| `GET` | `/medications/{patient_id}` | Get active medications |
| `PUT` | `/medications/{patient_id}/{drug_name}/status` | Update medication status |
| `GET` | `/medications/{patient_id}/check/{drug_name}` | Pre-prescribe safety check |

### Lab Results

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/labs/` | Submit lab result (auto-triggers rule engine) |
| `GET` | `/labs/{patient_id}` | Get patient lab results |
| `GET` | `/labs/{patient_id}/history/{test_name}` | Get historical values for a specific test |
| `GET` | `/labs/reference-ranges/all` | Get all reference ranges |

### Clinical Alerts

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/alerts/` | List alerts (query: `acknowledged`, `severity`) |
| `GET` | `/alerts/stats` | Alert statistics summary |
| `GET` | `/alerts/patient/{patient_id}` | Get alerts for a patient |
| `PUT` | `/alerts/{alert_id}/acknowledge` | Acknowledge an alert |
| `PUT` | `/alerts/{alert_id}/resolve` | Resolve an alert |
| `GET` | `/alerts/recommendations` | List all clinical recommendations |
| `GET` | `/alerts/recommendations/patient/{patient_id}` | Patient-specific recommendations |
| `PUT` | `/alerts/recommendations/{rec_id}/review` | Mark recommendation as reviewed |

### Workflow & Timeline

| Method | Endpoint | Description |
|---|---|---|
| `POST` | `/workflow/events` | Log a workflow event |
| `GET` | `/workflow/events/{patient_id}` | Get patient workflow events |
| `GET` | `/workflow/timeline/{patient_id}` | Get clinical decision timeline |
| `GET` | `/workflow/metrics` | Hospital-wide workflow metrics |
| `GET` | `/workflow/risk-radar/{patient_id}` | Multi-dimensional risk radar scores |

### Dashboard

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/dashboard/overview` | Hospital-wide dashboard summary |
| `GET` | `/dashboard/patient/{patient_id}/overview` | Comprehensive patient dashboard |

### Utilities

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `POST` | `/seed/demo-data` | Seed database with demo data |

---

## Clinical Rule Engine

The rule engine is the core intelligence layer. When new vitals, medications, or lab results are submitted, the engine evaluates them in real time and generates alerts and recommendations.

### Vital Sign Rules (`vital_rules.py`)
Monitors critical and warning thresholds for:
- **Heart Rate** — bradycardia (< 40) / tachycardia (> 150)
- **Blood Pressure** — hypertensive crisis (> 180/120) / hypotension (< 80/50)
- **Temperature** — hyperthermia (> 40°C) / hypothermia (< 35°C)
- **Respiratory Rate** — apnea risk (< 8) / tachypnea (> 30)
- **SpO2** — critical desaturation (< 88%) / mild hypoxia (< 92%)
- **Blood Glucose** — severe hypo (< 54) / hyperglycemia (> 400 mg/dL)

### Sepsis Detection (`sepsis_rules.py`)
Implements three validated clinical scoring systems:
- **qSOFA** — GCS < 15, RR ≥ 22, SBP ≤ 100
- **SIRS** — Temp, HR, RR, WBC criteria
- **Sepsis-3** — Combined qSOFA + organ dysfunction
- **Biomarker Analysis** — Lactate, procalcitonin, CRP thresholds

### Medication Safety (`medication_rules.py`)
- Drug-drug interaction database covering major classes (ACE inhibitors, SSRIs, MAOIs, NSAIDs, anticoagulants, statins, etc.)
- Severity classification (contraindicated / major / moderate / minor)
- Allergy cross-reactivity screening

### Lab Result Rules (`lab_rules.py`)
Panic-value detection for critical analytes:
- Glucose, Potassium (K+), Sodium (Na+), Calcium (Ca2+)
- Hemoglobin, Platelets, INR, Troponin
- Lactate, Creatinine, WBC

### Risk Calculator (`risk_calculator.py`)
Computes a 7-dimensional risk radar (each scored 0–100):

| Dimension | Factors |
|---|---|
| **Sepsis Risk** | qSOFA score, SIRS criteria, lactate, temperature, HR, WBC |
| **Cardiac Risk** | Heart rate extremes, BP abnormalities, troponin, SpO2 |
| **Fall Risk** | Age, medication count, altered consciousness, mobility |
| **Readmission Risk** | Length of stay, comorbidity count, prior admissions |
| **Medication Risk** | Drug interactions, allergy count, high-risk medications |
| **Infection Risk** | Temperature, WBC, procalcitonin, CRP, invasive devices |
| **Deterioration Risk** | Vital sign trends, lab trajectories, overall acuity |

---

## Healthcare Interoperability

### FHIR R4 Converter (`adapters/hl7_fhir/fhir_converter.py`)
Converts standard FHIR R4 resources into internal Clinical Guardian format:
- `Patient` → Internal patient record
- `Observation` → Vital signs (maps LOINC codes to vital types)
- `MedicationRequest` → Medication orders
- `AllergyIntolerance` → Allergy records

### HL7 v2.x Parser (`adapters/hl7_fhir/hl7_parser.py`)
Parses HL7 v2.x pipe-delimited messages:
- `MSH` — Message header
- `PID` — Patient identification
- `OBX` — Observations / results
- `PV1` — Patient visit
- `AL1` — Allergy information
- `RXA` — Pharmacy administration

### Unified Data Converter (`adapters/data_converters/converter.py`)
Single entry point that auto-detects incoming format (FHIR bundle or HL7 message) and converts to the internal CDSS data model.

---

## Frontend Pages

| Page | Route | Description |
|---|---|---|
| **Dashboard** | `/` | Hospital overview with stat cards, patient list, and active alerts |
| **Patients** | `/patients` | Searchable patient registry with status badges |
| **Patient Detail** | `/patients/:id` | Comprehensive patient view — vitals, medications, labs, alerts, risk radar, timeline |
| **Vital Signs** | `/vitals` | Per-patient vital sign monitoring and trend charts |
| **Medications** | `/medications` | Medication lists with drug-interaction safety panel |
| **Lab Results** | `/labs` | Lab result viewer with abnormal highlighting |
| **Alerts** | `/alerts` | Alert management — critical, high, medium, and resolved |
| **Recommendations** | `/recommendations` | Evidence-based clinical recommendations |
| **Timeline** | `/timeline` | Chronological clinical decision timeline |
| **Workflow** | `/workflow` | Hospital workflow events and operational metrics |

---

## Data Models

### Core Entities

| Model | Key Fields |
|---|---|
| **Patient** | `mrn`, `first_name`, `last_name`, `date_of_birth`, `gender`, `status`, `department`, `diagnosis`, `allergies`, `emergency_contact`, `insurance` |
| **VitalSigns** | `patient_id`, `heart_rate`, `systolic_bp`, `diastolic_bp`, `temperature`, `respiratory_rate`, `spo2`, `blood_glucose`, `gcs`, `pain_level`, `timestamp` |
| **Medication** | `patient_id`, `drug_name`, `dose`, `route`, `frequency`, `status`, `prescribed_by`, `interactions` |
| **LabResult** | `patient_id`, `test_name`, `value`, `unit`, `reference_range`, `status` (normal / abnormal / critical), `timestamp` |
| **ClinicalAlert** | `patient_id`, `type`, `severity`, `message`, `source`, `acknowledged`, `resolved`, `timestamp` |
| **Recommendation** | `patient_id`, `title`, `description`, `priority`, `category`, `evidence_level`, `reviewed` |
| **WorkflowEvent** | `patient_id`, `event_type`, `description`, `performed_by`, `timestamp` |

### MongoDB Collections

```
clinical_guardian
├── patients
├── vitals
├── medications
├── lab_results
├── alerts
├── recommendations
├── clinical_timeline
└── workflow_events
```

---

## Environment Variables

Create a `.env` file in the `backend/` directory:

```env
# Application
APP_NAME=Clinical Guardian CDSS
DEBUG=true

# MongoDB Atlas
MONGODB_URL=mongodb+srv://<username>:<password>@<cluster>.mongodb.net/?appName=<app>
DATABASE_NAME=clinical_guardian

# Frontend
FRONTEND_URL=http://localhost:3000

# JWT Authentication
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=480

# Redis (for Celery task queue)
REDIS_URL=redis://localhost:6379/0

# Clinical Thresholds
SEPSIS_SCORE_THRESHOLD=2
ALERT_CHECK_INTERVAL_SECONDS=300
```

---

## Contributing

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/your-feature`)
3. **Commit** your changes (`git commit -m 'Add new feature'`)
4. **Push** to the branch (`git push origin feature/your-feature`)
5. **Open** a Pull Request

Please ensure all new code includes appropriate type annotations (TypeScript / Python) and follows the existing project conventions.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  Built with care for clinicians who care for patients.
</p>
