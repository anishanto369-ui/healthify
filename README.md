# 🏥 HEALTHIFY - Sovereign Clinical Decision Support System (CDSS)

HEALTHIFY is an air-gapped, Zero-Trust AI Medical Assistant designed for hospital environments. It intercepts clinical notes, redacts Patient Identifiable Information (PII) locally, and cross-references treatments against a localized vector database of regulatory protocols (e.g., DHA guidelines) without ever sending patient data to the public internet.

## 🚀 Enterprise Features
* **Zero-Trust Privacy Shield:** Utilizes local regex and NLP to scrub names and PII before LLM processing.
* **Vectorized Patient Memory:** Integrates `ChromaDB` to maintain localized patient history and flag dangerous drug interactions (e.g., allergy warnings).
* **Regulatory RAG Pipeline:** Cross-references clinical decisions against ingested medical PDFs and text laws to ensure absolute compliance.
* **Dual-Server Architecture:** A lightweight, responsive UI powered by an asynchronous Python/FastAPI backend.

## 🛠️ Tech Stack
* **Backend:** Python, FastAPI, LangGraph, Uvicorn
* **AI/RAG:** ChromaDB, Sentence-Transformers, Local LLM Orchestration
* **Frontend:** HTML5, TailwindCSS (Dark Mode), Vanilla JS
