from flask import Flask
import socket
import os

app = Flask(__name__)

@app.route('/')
def accueil():
    nom_serveur = socket.gethostname()
    return f"""
    <h1>Application Python avec Docker + Ansible</h1>
    <p>Je tourne sur le serveur : <b>{nom_serveur}</b></p>
    <p>Formation MOKOBE - Module 4</p>
    <p>Version : 1.0</p>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
