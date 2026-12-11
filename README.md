# Formation Ansible - Projet Fil Rouge MOKOBE

Projet Ansible complet : déploiement d'une infrastructure en 1 commande.

## Architecture

- **web1 / web2** : Serveurs Web Nginx + Application Python Flask dans Docker
- **db1** : Serveur Base de Données PostgreSQL
- **Control Node** : WSL2 Ubuntu - Ansible Core 2.21.5

## Structure
ansible-lab/
├── inventory.ini
├── site.yml
├── roles/
│ ├── common/ -> Sécurité de base (UFW, outils, user devops)
│ ├── webserver/ -> Nginx + page HTML
│ ├── database/ -> PostgreSQL
│ └── app/ -> Application Python + Dockerfile

Code

## Lancer le projet

```bash
ansible-playbook -i inventory.ini site.yml

**Explication :** `.md` = Markdown

Vérification
Nginx : http://10.3.37.100
App Python : http://10.3.37.100:5000
PostgreSQL : systemctl is-active postgresql (sur db1)
Auteur
Mohamed Kobenan - Formation MOKOBE


**Explication :** `.md` = Markdown, le langage pour écrire des documents jolis sur 【entity-GitHub¦canonical_name=GitHub】. `#` = titre, `##` = sous-titre, ` ``` ` = bloc de code, `-` = liste.
