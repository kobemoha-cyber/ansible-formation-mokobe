#!/usr/bin/env python3
import json
import sys
import os

# Lire la source des serveurs, a cote du script
dossier = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(dossier, "serveurs.json")) as f:
    source = json.load(f)

# Construire l'inventaire au format Ansible
inventaire = {
    "_meta": {"hostvars": {}},
    "all": {
        "vars": {
            "ansible_user": "ansible",
            "ansible_connection": "ssh",
            "ansible_python_interpreter": "/usr/bin/python3"
        },
        "children": ["webservers", "dbservers", "ungrouped"]
    },
    "webservers": {"hosts": []},
    "dbservers": {"hosts": []},
    "ungrouped": {"hosts": []}
}

for groupe, serveurs in source.items():
    for serveur in serveurs:
        nom = serveur["name"]
        inventaire[groupe]["hosts"].append(nom)
        inventaire["_meta"]["hostvars"][nom] = {
            "ansible_host": serveur["ip"]
        }

# Repondre a Ansible selon l'argument
if len(sys.argv) == 2 and sys.argv[1] == "--list":
    print(json.dumps(inventaire, indent=2))
elif len(sys.argv) == 3 and sys.argv[1] == "--host":
    nom = sys.argv[2]
    print(json.dumps(inventaire["_meta"]["hostvars"].get(nom, {}), indent=2))
else:
    print(json.dumps(inventaire, indent=2))
