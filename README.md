# AWS DevOps Project

## Project Overview

A Flask application deployed on AWS using Docker and an automated CI/CD pipeline with GitHub Actions.

## Technologies Used

- Python 3.12 and Flask
- Gunicorn
- Docker
- Git and GitHub
- GitHub Actions
- AWS IAM and OIDC
- Amazon ECR
- Amazon EC2 (Ubuntu)
- AWS Systems Manager (SSM)
- Amazon CloudWatch
- Pytest

## Architecture

See [Architecture Diagram](architecture.md).

## CI/CD Pipeline

1. Developer pushes code to GitHub.
2. GitHub Actions installs dependencies.
3. Pytest runs automated tests.
4. Docker builds the application image.
5. GitHub OIDC authenticates with AWS IAM.
6. Docker image is pushed to Amazon ECR.
7. AWS Systems Manager triggers deployment on EC2.
8. EC2 pulls and runs the latest Docker image.
9. CloudWatch collects application logs and system metrics.

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Application homepage |
| `/health` | Application health check |

## Run Locally

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the application:

```powershell
python app.py
```

## Run Automated Tests

```powershell
pip install -r requirements-dev.txt
python -m pytest -v
```

## Build and Run with Docker

Build the image:

```powershell
docker build -t devops-python-app .
```

Run the container:

```powershell
docker run -d --name devops-python-container -p 5000:5000 devops-python-app
```

Open `http://localhost:5000` in your browser.

## Security

- GitHub OIDC authentication instead of long-lived AWS access keys.
- Least-privilege IAM permissions for ECR image publishing.
- Docker container runs as a non-root user.
- EC2 administration through AWS Systems Manager instead of SSH.
- ECR image scanning enabled on push.
- Trivy scans Docker images for OS and library vulnerabilities.
- GitHub Actions blocks deployment if HIGH or CRITICAL vulnerabilities are detected.
- Debian security packages updated during Docker image build.

## Monitoring

- CloudWatch Logs collects application logs.
- CloudWatch Agent collects memory and disk metrics.
- EC2 provides CPU and network metrics.
- Log retention configured for 7 days.

## Project Status

- Automated tests passing (3 tests).
- GitHub Actions CI/CD pipeline successful.
- Docker image built and pushed to Amazon ECR.
- Trivy vulnerability scan passing.
- HIGH and CRITICAL vulnerabilities checked before deployment.
- Application automatically deployed to AWS EC2.
- Application running with Gunicorn.
- Live health check verified successfully (HTTP 200).
- CloudWatch logging and monitoring configured.
