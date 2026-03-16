# Ansible Deployment

This folder contains an Ansible playbook to deploy the Docker container locally.

## Prerequisites

- Ansible (>= 2.14)
- `community.docker` collection
- Docker engine running on the host

## Setup

Install the required collection:

```bash
ansible-galaxy collection install -r requirements.yml
```

## Run

From the root of the repository:

```bash
ansible-playbook -i ansible/inventory.yml ansible/site.yml
```

After the play completes, the app is reachable at http://localhost:8080
