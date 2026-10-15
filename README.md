# Security Pipeline Demo

A deliberately small Flask website for trying the team's GitHub Actions security workflow. It has no database, authentication, payment processing, or real customer data.

## Run locally with Docker

```bash
docker build -t security-pipeline-demo .
docker run --rm -p 5000:5000 -e SECRET_KEY='local-demo-key' security-pipeline-demo
```

Open `http://localhost:5000`.

Or run without Docker:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

## Useful routes

- `/` — home page with forms and product list
- `/search?q=lamp` — query parameter and HTML response
- `/feedback` — POST form
- `/api/products` — JSON endpoint
- `/health` — health check

## Trying the CI workflow

1. Push this folder to a GitHub repository.
2. Add the updated workflow under `.github/workflows/code-security-assessment.yml`.
3. Set repository variable `DAST_TARGET_URL` to a publicly reachable URL for this demo, or supply `target_url` when manually dispatching the workflow.
4. Run the workflow and inspect each job's logs and artifacts.

**Important:** `localhost` on a GitHub-hosted runner refers to the runner itself, not your computer. For ZAP, deploy this demo to a temporary test host you control, or run the workflow with a self-hosted runner that can reach your local test service. Do not expose this training app to the public internet longer than necessary.

## Expected training observations

- **ZAP Baseline:** may flag missing common security headers or other passive configuration observations.
- **Checkov image scan:** the Dockerfile intentionally does not switch to a non-root user, which is a useful container-hardening finding.
- **Semgrep:** the app includes debug mode enabled as an intentionally insecure training configuration; whether it is reported depends on the rulesets selected.
- **Trivy:** checks the base image and installed OS/Python packages for known vulnerabilities; results can change over time.
- **Gitleaks:** there is no real credential committed. It may report no findings, which is expected.

This is a scanner-training sample, not a production-ready application. It intentionally omits several production hardening controls. Do not add real credentials or customer data.
