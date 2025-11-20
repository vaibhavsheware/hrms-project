Elastic Beanstalk (Browser Zip) Deploy Guide

This file explains how to deploy the project to AWS Elastic Beanstalk using the console "Upload and deploy" (zip file).

Steps — produce the zip locally
1. Activate your venv (optional):
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
2. Ensure `requirements.txt` exists and is up-to-date:
   ```powershell
   python -m pip freeze | Out-File -Encoding utf8 requirements.txt
   ```
3. Create the deploy zip using the included helper:
   ```powershell
   .\create_deploy_zip.ps1 -OutputFile hr_ms_deploy.zip
   ```

What to include in the zip
- `main.py` and other application `.py` files (already selected in the helper)
- `requirements.txt` and `Procfile`
- `uploads/` (optional) — leave empty directory if you want persisted uploads on host

Elastic Beanstalk console steps (browser)
1. Open AWS Console → Elastic Beanstalk → Create application.
   - Platform: select "Python" (choose a supported runtime that matches your Python version), or "Docker" if you prefer to use Dockerfile.
2. Create environment (Web server environment)
   - Upload and deploy: choose `hr_ms_deploy.zip` created earlier.
3. After environment is created, configure environment variables (Configuration → Software):
   - `SECRET_KEY` (your JWT secret)
   - `DATABASE_URL` (if you want RDS or external DB)
   - `CELERY_BROKER_URL` and `CELERY_RESULT_BACKEND` (point to Redis/ElastiCache)
4. Security groups / ports: EB Python platform expects app to bind to port `8080` (Procfile uses `:8080`), make sure ALB/SGs allow traffic.

Notes about Celery and background workers
- Browser zip deploy starts only the web process. To run Celery workers you have several options:
  1. Create a second Elastic Beanstalk environment of the "Worker" tier and configure it to run a Celery worker command (or use a Procfile to define a `worker` process). The worker environment can be triggered via SQS if you adapt your queueing.
  2. Run a separate EC2/ECS or Fargate service (recommended for production) to run Celery workers that connect to the same Redis/ElastiCache.
  3. Use AWS Batch/ECS to run ephemeral workers.

Post-deploy checks
- Visit the EB environment URL to confirm `GET /` or `GET /docs` responds.
- Set environment variables via the console (Configuration → Software) before or after deploy.
- For Redis/DB, it's recommended to provision ElastiCache / RDS and point `CELERY_BROKER_URL` / `DATABASE_URL` to those services rather than running them inside the EB instance.

If you want, I can:
- create a Dockerrun.aws.json (for multicontainer) or a Dockerfile-based zip instead, or
- prepare an Elastic Beanstalk worker environment config for Celery (Procfile + sample `.ebextensions`) and add it to the repo.
