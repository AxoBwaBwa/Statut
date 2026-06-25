from pypresence import Presence
import time
import os

CLIENT_ID = os.getenv("CLIENT_ID")

if not CLIENT_ID:
    print("CLIENT_ID manquant dans les variables d'environnement")
    exit()

RPC = Presence(CLIENT_ID)
RPC.connect()

RPC.update(
    details="Je fais ce que je veux",
    state="Compteur personnalisé",
    large_image="logo",
    large_text="Mon projet",
    start=time.time()
)

print("RPC lancé")

try:
    while True:
        time.sleep(15)
except KeyboardInterrupt:
    print("Arrêt du RPC")