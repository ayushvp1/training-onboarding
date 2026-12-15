# Training Onboarding

A sample Day 0 onboarding project demonstrating a Flask application,
containerisation, CI/CD pipeline structure, Kubernetes manifests,
guardrails, and a basic LangGraph workflow.

## Project structure

- `app.py` - Flask application with home and health endpoints.
- `requirements.txt` - Python dependencies.
- `Dockerfile` - Container build instructions.
- `Jenkinsfile` - Example Jenkins pipeline for build, ECR push, and ECS deployment.
- `k8s/` - Kubernetes Deployment and Service manifests.
- `guardrails/` - Basic input and output checks.
- `langgraph_agent.py` - Simple LangGraph support workflow.
- `litellm_config.yaml` - Example local LiteLLM model configuration.

## Run locally

```bash
pip install -r requirements.txt
python app.py
