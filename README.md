# GCP LLM Documentation Assistant (Prototype)

This project is a reference implementation of an end-to-end application that
combines:

* A FastAPI backend to expose a documentation Q&A API
* A Streamlit frontend for interactive querying
* JWT-based authentication hooks suitable for integration with Google Identity
* Placeholders for storing query logs in Firestore and analytics in BigQuery
* Example GitHub Actions workflows for CI and Cloud Run deployment

The implementation is intentionally lightweight and designed for educational /
portfolio purposes. It demonstrates the architectural patterns for integrating
LLM-style question answering into a controlled environment with proper
authentication and audit, without bundling any proprietary credentials.
