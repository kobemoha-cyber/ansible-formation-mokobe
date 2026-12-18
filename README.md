# Formation Ansible - Projet Fil Rouge MOKOBE

![Ansible](https://img.shields.io/badge/Ansible-Core%202.21.5-red)
![Docker](https://img.shields.io/badge/Docker-Flask-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![License](https://img.shields.io/badge/License-MIT-green)

Projet Ansible complet : déploiement d'une infrastructure en 1 commande.

## Architecture                                                                                                         Control Node
WSL2 Ubuntu
Ansible 2.21.5                                                                                                          +---------+---------+
| SSH
+---------------+---------------+
| | |
+-----v-----+ +-----v-----+ +-----v-----+

web1
web2
db1
10.3.37.100
10.3.37.97
10.3.37.102
Nginx :80
Nginx :80
PostgreSQL
Flask:5000
Flask:5000
Fail2Ban
Docker
Docker
Fail2Ban
Fail2Ban

- **web1 / web2** : Serveurs Web Nginx + Application Python Flask dans Docker
- **db1** : Serveur Base de Données PostgreSQL
- **Control Node** : WSL2 Ubuntu - Ansible Core 2.21.5
- **Tous les serveurs** : UFW, Fail2Ban, outils de base, utilisateur devops

## Structure
ansible-lab/
├── ansible.cfg
├── inventory.ini
├── site.yml
├── verify.yml
├── group_vars/
│ ├── webservers.yml
│ └── dbservers.yml
├── roles/
│ ├── common/ -> Sécurité de base (UFW, Fail2Ban, outils, user devops)
│ ├── webserver/ -> Nginx + page HTML + pare-feu Nginx Full
│ ├── database/ -> PostgreSQL
│ └── app/ -> Application Python Flask + Dockerfile
└── README.md                                                                                                            
## Prérequis

- Ansible Core 2.21.5 sur le Control Node
- Accès SSH par clé vers web1, web2, db1
- Utilisateur `ansible` avec sudo NOPASSWD sur les serveurs
- Collection `community.docker` et rôle `geerlingguy.docker`

```bash
ansible-galaxy collection install community.docker
ansible-galaxy role install geerlingguy.docker
