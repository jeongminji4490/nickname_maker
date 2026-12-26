![Screenshot 2026-12-20 at 10 27 27 PM](https://github.com/user-attachments/assets/cd9770c2-8044-4661-aee6-97baedb14d63)


# Nickname Maker
LLM-based Nickname Recommendation Web Service

[![Language](https://img.shields.io/badge/language-Korean-blue.svg)](./README.ko.md)

## 📌 Project Overview

- Planned and developed a website that uses AI to recommend English nicknames based on user-provided information.
- Built and deployed the application to gain hands-on experience with Docker.
- **Development Period**: v2.0.0 - 4 Days | v1.0.0 - 5 Days
- **URL**: https://getuniquename.com/

## ✨ Key Features

### Nickname Recommendation

- Generates personalized English nickname recommendations using an LLM based on user inputs, including name, gender, age, preferred vibe, MBTI, purpose, and interests.

## 🛠 Tech Stack

| Layer | Stacks |
| --- | --- |
| **Client** | Reflex (Web UI) |
| **Server** | FastAPI, Docker, AWS EC2 |
| Infrastructure | AWS Route 53, CloudFront |
| **CI/CD** | GitHub Actions |
| **LLM** | OpenAI gpt-6-luna |

## Project Architecture

<img width="2947" height="3373" alt="image" src="https://github.com/user-attachments/assets/50cef12d-16da-4cf2-9737-b4f2397dc6c7" />

### UI and Backend API Server

- **Python-based Reflex & FastAPI**:
  - Used **Reflex** to build the web UI.
  - Separated the backend using **FastAPI** to support potential future expansion to other platforms, such as mobile applications built with Flutter.

### Deployment and Infrastructure

- **Docker & Docker Compose**:
  - Built and configured the runtime environment using Docker images to ensure consistency across environments.
  - Used Docker Compose to separate the Reflex UI and FastAPI server into independent containers. Configured separate Compose files for development and production environments to provide flexible service management.
- **AWS EC2**: Cloud server hosting.
- **AWS Route 53**: Custom domain registration and management.
- **AWS CloudFront**: Enabled HTTPS communication through ACM certificate integration.
- **GitHub Actions**: Automated deployment through a CI/CD pipeline.

## 🔍 Troubleshooting

### SSH Connection Failure When Deploying to EC2 with Docker via GitHub Actions

- **Error**: `2026/04/27 13:48:28 dial tcp ***:22: i/o timeout`
- **Root Cause**:
  - SSH uses port 22, which was restricted to a specific IP address (my local machine) for security reasons.
  - However, GitHub Actions uses ephemeral runners whose IP addresses can change between workflow executions. As a result, the EC2 instance's inbound rules blocked the connection, causing a timeout.
- **Solution**:
  - **Option 1 (Not Selected)**: Opening port 22 to all IP addresses (`0.0.0.0/0`) was not selected because it is not recommended from a security perspective.
  - **Option 2 (Selected)**: Used **AWS Systems Manager (SSM)** to securely access the EC2 instance through authenticated sessions without opening port 22.

### Git Permission and Environment Variable Issues During AWS SSM Configuration

- **Error**: `fatal: detected dubious ownership in repository at '/home/ubuntu/nickname_maker'`
- **Root Cause**:
  1. **Dubious Ownership**: Due to Git security updates, Git treats a directory as untrusted when the user executing a command (`ssm-user`) differs from the directory owner (`ubuntu`).
  2. **Missing `$HOME` Variable**: Environment variables were not loaded during SSM command execution, preventing Git from locating the user's `.gitconfig` file.
- **Solution**:
  - Explicitly set the home directory and modified the command to execute Git operations under the `ubuntu` user's permissions using `sudo -u ubuntu -i bash -c`.

  ```bash
  "export HOME=/home/ubuntu",
  "sudo -u ubuntu -i bash -c \"cd /home/ubuntu/nickname_maker && ...\""
  ```

## 📈 Project Outcomes

- **GitHub Actions-based CI/CD**: Successfully built an automated deployment pipeline for a Docker