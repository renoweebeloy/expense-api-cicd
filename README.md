# Expense Tracker API — Automated CI/CD Pipeline

## Tools Used
- **CI/CD Platform:** GitHub Actions
- **Deployment Target:** Render (Web Service)
- **Framework & Testing:** FastAPI, Uvicorn, pytest

## How to Manually Trigger the Pipeline
1. Open the repository on GitHub and click the **Actions** tab.
2. Select **API CI/CD Pipeline** from the workflows list on the left.
3. Click the **Run workflow** dropdown, select the `main` branch, and click **Run workflow**.

## Pipeline Walkthrough
1. **Trigger:** Runs automatically on any push to `main` or `feature/**` branches (or via manual trigger).
2. **Build:** Checks out the repository, sets up Python 3.11, and installs dependencies from `requirements.txt`.
3. **Test:** Executes all unit and integration tests using `pytest`. If any test fails, the pipeline stops immediately.
4. **Artifact:** Packages the verified application into `api-dist.zip` and uploads it as a GitHub Actions artifact.
5. **Deployment Gate:** Proceeds to deployment only if the CI job passed and the push is on the `main` branch.
6. **Deploy:** Calls the Render Deploy Hook to trigger a live release.
7. **Health Check:** Polls the live `/health` endpoint until it returns HTTP `200 OK` to verify the deployment succeeded.