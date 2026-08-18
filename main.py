from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import config

app = FastAPI(title="Juan Camilo Pérez - Personal Site")
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

CONTENT = {
    "es": {
        "hero": {
            "eyebrow": "DATA SCIENTIST · FOUNDER",
            "title": "Juan Camilo Pérez Peña",
            "subtitle": "Convierto datos crudos en decisiones — y en empresas.",
            "desc": "7 años diseñando sistemas de machine learning end-to-end: desde la ingesta de datos hasta modelos en producción. Hoy construyo Zuhe Energy, mi propia startup de energía solar.",
            "ctaPrimary": "Hablemos",
            "ctaSecondary": "Ver mi CV",
        },
        "about": {
            "label": "SOBRE MÍ",
            "title": "De analista de fraude a fundador de startup",
            "body": "Empecé escribiendo modelos para detectar fraude bancario y terminé liderando la estrategia tecnológica completa de una empresa de energía solar. En el camino pasé por banca, salud, farma y energía — siempre con el mismo hilo conductor: convertir datos desordenados en sistemas que alguien pueda usar todos los días.\n\nMe mueve tanto construir el modelo como explicarlo: he formado equipos en Power BI, mentoreado analistas junior y traducido matemáticas complejas para gente que solo quiere saber si el número está bien.",
            "facts": [
                {"label": "Experiencia", "value": "7 años"},
                {"label": "Idiomas", "value": "ES · EN"},
                {"label": "Base", "value": "Bogotá / Barcelona"},
                {"label": "Ahora", "value": "Cofundador @ Zuhe Energy"},
            ],
        },
        "zuhe": {
            "label": "MI STARTUP",
            "title": "Zuhe Energy",
            "role": "Cofundador & CDTO",
            "period": "Ene 2025 — Presente · Barcelona",
            "desc": "Monitorizamos y gestionamos instalaciones de energía solar fotovoltaica en tiempo real. Diseñé la arquitectura cloud, los pipelines IoT y lidero todo el desarrollo — frontend, backend y datos — desde cero.",
            "stats": [
                {"value": "14", "label": "clientes activos"},
                {"value": "~200", "label": "kWp desplegados"},
                {"value": "100%", "label": "stack propio"},
            ],
            "bullets": [
                "Plataforma web completa (frontend + backend) desarrollada desde cero",
                "Arquitectura cloud centralizada: bases de datos, APIs y seguridad",
                "Pipelines ETL en tiempo real integrados con sistemas IoT de las plantas",
                "Tableros gerenciales de producción, rendimiento y alertas operativas",
                "Apps de seguimiento para usuarios finales sobre su consumo y generación",
            ],
        },
        "experience": {
            "label": "TRAYECTORIA",
            "title": "Experiencia profesional",
            "roles": [
                {
                    "period": "2025 — Presente",
                    "role": "Cofundador & CDTO",
                    "company": "Zuhe Energy",
                    "location": "Barcelona",
                    "bullets": [
                        "Liderazgo técnico integral: arquitectura de datos, despliegue y producción.",
                        "Integración IoT con pipelines ETL en tiempo real.",
                    ],
                },
                {
                    "period": "Dic 2025 — Presente",
                    "role": "Data Analyst",
                    "company": "Ambulancias Grup La Pau",
                    "location": "Barcelona",
                    "bullets": [
                        "Centralización de datos de ERP, facturación, RRHH y proveedores.",
                        "Sistema de gestión de inventario con base de datos y códigos de barras.",
                    ],
                },
                {
                    "period": "2021 — 2025",
                    "role": "Senior Fraud Detection Analyst",
                    "company": "Banco Falabella",
                    "location": "Bogotá",
                    "bullets": [
                        "Reducción de la tasa de fraude del 0,5% al 0,07% con modelos de ensemble.",
                        "Dashboards en tiempo real para alta dirección (Power BI, Qlik Sense, Looker).",
                    ],
                },
                {
                    "period": "2020 — 2021",
                    "role": "Project Analyst",
                    "company": "Banco de Bogotá",
                    "location": "Bogotá",
                    "bullets": [
                        "Red neuronal con 85% de precisión para estimar rangos salariales.",
                        "Diseño de ETLs, bases de datos y dashboards de BI.",
                    ],
                },
                {
                    "period": "2019 — 2020",
                    "role": "Artificial Intelligence Lead",
                    "company": "GJX",
                    "location": "Bogotá",
                    "bullets": [
                        "Modelos ML para enfermedades raras y proyecciones COVID-19.",
                        "Formación en Power BI a equipos corporativos.",
                    ],
                },
            ],
        },
        "projects": {
            "label": "IMPACTO",
            "title": "Proyectos destacados",
            "items": [
                {
                    "metric": "14 · 200kWp",
                    "name": "Zuhe Energy",
                    "desc": "Plataforma end-to-end de monitorización solar, construida desde cero.",
                },
                {
                    "metric": "0.5% → 0.07%",
                    "name": "Detección de fraude",
                    "desc": "Modelos de ensemble ML que redujeron la tasa de fraude en Banco Falabella.",
                },
                {
                    "metric": "85%",
                    "name": "Estimación salarial con red neuronal",
                    "desc": "Modelo para estimar rangos salariales de trabajadores independientes.",
                },
                {
                    "metric": "End-to-end",
                    "name": "Gestión de inventario",
                    "desc": "Base de datos, interfaz web y códigos de barras para Ambulancias Grup La Pau.",
                },
            ],
        },
        "skills": {
            "label": "CAJA DE HERRAMIENTAS",
            "title": "Habilidades técnicas",
            "categories": [
                {"name": "Machine Learning", "tags": ["XGBoost", "LightGBM", "TensorFlow", "PyTorch", "Keras", "Scikit-learn"]},
                {"name": "Lenguajes", "tags": ["Python", "R", "SQL", "MATLAB", "Stata", "VBA"]},
                {"name": "MLOps & Cloud", "tags": ["MLflow", "Azure AutoML", "Azure", "AWS", "GCP", "Databricks", "Spark"]},
                {"name": "Ingeniería de datos", "tags": ["FastAPI", "Pandas", "Dask", "ETL/ELT", "Web Scraping", "Git"]},
                {"name": "BI & Visualización", "tags": ["Power BI", "Tableau", "Qlik Sense", "Looker", "Streamlit", "Reflex"]},
                {"name": "Bases de datos", "tags": ["SQL Server", "PostgreSQL", "MongoDB", "Supabase"]},
            ],
        },
        "education": {
            "label": "FORMACIÓN",
            "title": "Educación",
            "certsLabel": "CERTIFICACIONES",
            "items": [
                {"name": "Máster en Gestión de Tecnología y Comunicaciones", "school": "Universitat Ramon Llull – La Salle", "period": "2025 — 2026"},
                {"name": "Máster en Data Analytics Intelligence", "school": "Universidad de los Andes", "period": "2021 — 2023"},
                {"name": "Certificación en Data Science", "school": "Correlation One", "period": "2019"},
                {"name": "Ing. Industrial + Ing. Electrónica", "school": "Universidad de los Andes", "period": "2014 — 2020"},
            ],
            "certs": [
                "Scrum Foundation Professional — CertiProf",
                "Scrum Master Certificación Mundial — Netxus / Udemy",
                "Kanban Foundation (KIKF) — Lean Kanban University",
                "Deep Learning Specialization — deeplearning.ai",
                "Azure Fundamentals & Data/IA — Microsoft",
                "Power BI & AI in Power BI — Microsoft",
            ],
        },
        "contact": {
            "label": "CONTACTO",
            "title": "¿Hablamos de tu próximo proyecto de datos?",
            "body": "Disponible para consultoría freelance, roles de Data Science / ML, o simplemente para conversar sobre energía, datos y startups.",
            "ctaMail": "Escríbeme",
            "ctaWa": "WhatsApp",
            "location": "Bogotá, Colombia · Barcelona, España",
        },
    },
    "en": {
        "hero": {
            "eyebrow": "DATA SCIENTIST · FOUNDER",
            "title": "Juan Camilo Pérez Peña",
            "subtitle": "I turn raw data into decisions — and into companies.",
            "desc": "7 years designing end-to-end machine learning systems, from data ingestion to models in production. Right now I'm building Zuhe Energy, my own solar-energy startup.",
            "ctaPrimary": "Let's talk",
            "ctaSecondary": "View my CV",
        },
        "about": {
            "label": "ABOUT ME",
            "title": "From fraud analyst to startup founder",
            "body": "I started writing models to catch bank fraud and ended up leading the full tech strategy of a solar-energy company. Along the way: banking, healthcare, pharma, energy — always the same thread: turning messy data into systems people actually use every day.\n\nI care as much about building the model as explaining it: I've trained teams in Power BI, mentored junior analysts, and translated complex math for people who just want to know if the number is right.",
            "facts": [
                {"label": "Experience", "value": "7 years"},
                {"label": "Languages", "value": "ES · EN"},
                {"label": "Based in", "value": "Bogotá / Barcelona"},
                {"label": "Currently", "value": "Co-founder @ Zuhe Energy"},
            ],
        },
        "zuhe": {
            "label": "MY STARTUP",
            "title": "Zuhe Energy",
            "role": "Co-founder & CDTO",
            "period": "Jan 2025 — Present · Barcelona",
            "desc": "We monitor and manage solar photovoltaic installations in real time. I designed the cloud architecture, the IoT pipelines, and lead all of development — frontend, backend and data — from scratch.",
            "stats": [
                {"value": "14", "label": "active clients"},
                {"value": "~200", "label": "kWp deployed"},
                {"value": "100%", "label": "in-house stack"},
            ],
            "bullets": [
                "Full web platform (frontend + backend) built from the ground up",
                "Centralized cloud architecture: databases, APIs and security",
                "Real-time ETL pipelines integrated with plant IoT systems",
                "Management dashboards for production, performance and alerts",
                "End-user tracking apps for consumption and generation",
            ],
        },
        "experience": {
            "label": "CAREER",
            "title": "Professional experience",
            "roles": [
                {
                    "period": "2025 — Present",
                    "role": "Co-founder & CDTO",
                    "company": "Zuhe Energy",
                    "location": "Barcelona",
                    "bullets": [
                        "Full technical leadership: data architecture, deployment and production.",
                        "IoT integration with real-time ETL pipelines.",
                    ],
                },
                {
                    "period": "Dec 2025 — Present",
                    "role": "Data Analyst",
                    "company": "Ambulancias Grup La Pau",
                    "location": "Barcelona",
                    "bullets": [
                        "Centralized ERP, billing, HR and vendor API data.",
                        "Built inventory system with database and barcode tracking.",
                    ],
                },
                {
                    "period": "2021 — 2025",
                    "role": "Senior Fraud Detection Analyst",
                    "company": "Banco Falabella",
                    "location": "Bogotá",
                    "bullets": [
                        "Cut fraud rate from 0.5% to 0.07% using ensemble ML models.",
                        "Real-time dashboards for leadership (Power BI, Qlik Sense, Looker).",
                    ],
                },
                {
                    "period": "2020 — 2021",
                    "role": "Project Analyst",
                    "company": "Banco de Bogotá",
                    "location": "Bogotá",
                    "bullets": [
                        "Neural network with 85% accuracy estimating salary ranges.",
                        "Designed ETLs, databases and BI dashboards.",
                    ],
                },
                {
                    "period": "2019 — 2020",
                    "role": "Artificial Intelligence Lead",
                    "company": "GJX",
                    "location": "Bogotá",
                    "bullets": [
                        "ML models for rare diseases and COVID-19 projections.",
                        "Power BI training for corporate client teams.",
                    ],
                },
            ],
        },
        "projects": {
            "label": "IMPACT",
            "title": "Featured projects",
            "items": [
                {
                    "metric": "14 · 200kWp",
                    "name": "Zuhe Energy",
                    "desc": "End-to-end solar monitoring platform, built from scratch.",
                },
                {
                    "metric": "0.5% → 0.07%",
                    "name": "Fraud detection",
                    "desc": "Ensemble ML models that cut the fraud rate at Banco Falabella.",
                },
                {
                    "metric": "85%",
                    "name": "Neural network salary estimator",
                    "desc": "Model estimating salary ranges for independent workers.",
                },
                {
                    "metric": "End-to-end",
                    "name": "Inventory management",
                    "desc": "Database, web interface and barcode system for Ambulancias Grup La Pau.",
                },
            ],
        },
        "skills": {
            "label": "TOOLKIT",
            "title": "Technical skills",
            "categories": [
                {"name": "Machine Learning", "tags": ["XGBoost", "LightGBM", "TensorFlow", "PyTorch", "Keras", "Scikit-learn"]},
                {"name": "Languages", "tags": ["Python", "R", "SQL", "MATLAB", "Stata", "VBA"]},
                {"name": "MLOps & Cloud", "tags": ["MLflow", "Azure AutoML", "Azure", "AWS", "GCP", "Databricks", "Spark"]},
                {"name": "Data Engineering", "tags": ["FastAPI", "Pandas", "Dask", "ETL/ELT", "Web Scraping", "Git"]},
                {"name": "BI & Visualization", "tags": ["Power BI", "Tableau", "Qlik Sense", "Looker", "Streamlit", "Reflex"]},
                {"name": "Databases", "tags": ["SQL Server", "PostgreSQL", "MongoDB", "Supabase"]},
            ],
        },
        "education": {
            "label": "EDUCATION",
            "title": "Education",
            "certsLabel": "CERTIFICATIONS",
            "items": [
                {"name": "MSc in Technology & Communications Management", "school": "Universitat Ramon Llull – La Salle", "period": "2025 — 2026"},
                {"name": "MSc in Data Analytics Intelligence", "school": "Universidad de los Andes", "period": "2021 — 2023"},
                {"name": "Data Science Certification Program", "school": "Correlation One", "period": "2019"},
                {"name": "BSc Industrial Eng. + Electronic Eng.", "school": "Universidad de los Andes", "period": "2014 — 2020"},
            ],
            "certs": [
                "Scrum Foundation Professional — CertiProf",
                "Scrum Master World Certification — Netxus / Udemy",
                "Kanban Foundation (KIKF) — Lean Kanban University",
                "Deep Learning Specialization — deeplearning.ai",
                "Azure Fundamentals & Data/AI — Microsoft",
                "Power BI & AI in Power BI — Microsoft",
            ],
        },
        "contact": {
            "label": "CONTACT",
            "title": "Let's talk about your next data project",
            "body": "Available for freelance consulting, Data Science / ML roles, or just to chat about energy, data and startups.",
            "ctaMail": "Email me",
            "ctaWa": "WhatsApp",
            "location": "Bogotá, Colombia · Barcelona, Spain",
        },
    },
}

@app.get("/", response_class=HTMLResponse)
async def index(request: Request, lang: str = "es"):
    if lang not in CONTENT:
        lang = "es"
    t = CONTENT[lang]
    exp_roles = [
        {**role, "index": i, "even": i % 2 == 0, "reveal_id": f"exp-{i}"}
        for i, role in enumerate(t["experience"]["roles"])
    ]
    return templates.TemplateResponse(
        name="index.html",
        request=request,
        context={
            "request": request,
            "t": t,
            "lang": lang,
            "lang_label": "EN" if lang == "es" else "ES",
            "other_lang": "en" if lang == "es" else "es",
            "mailto_href": config.MAILTO_HREF,
            "wa_href": config.WA_HREF,
            "exp_roles": exp_roles,
            "cfg": config,
        },
    )
