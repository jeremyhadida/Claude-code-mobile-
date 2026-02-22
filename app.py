# ============================================================
# TABLEAU DE BORD ANALYTICS - TRAILERS
# ============================================================
# Pour lancer : python app.py
# Puis ouvrez votre navigateur sur : http://localhost:5000
# ============================================================

from flask import Flask, render_template, jsonify
import json
import os

app = Flask(__name__)

# --- Chargement des données ---
def charger_donnees():
    """Lit les données depuis le fichier trailers.json"""
    chemin = os.path.join(os.path.dirname(__file__), "trailers.json")
    with open(chemin, "r", encoding="utf-8") as f:
        return json.load(f)

# --- Page principale (le tableau de bord) ---
@app.route("/")
def tableau_de_bord():
    donnees = charger_donnees()
    trailers = donnees["trailers"]

    # Calcul des statistiques globales
    total_vues       = sum(t["vues"]  for t in trailers)
    total_likes      = sum(t["likes"] for t in trailers)
    total_commentaires = sum(t["commentaires"] for t in trailers)
    meilleur_trailer = max(trailers, key=lambda t: t["vues"])

    stats = {
        "total_vues":          total_vues,
        "total_likes":         total_likes,
        "total_commentaires":  total_commentaires,
        "meilleur_trailer":    meilleur_trailer["titre"],
        "nombre_trailers":     len(trailers),
    }

    return render_template("dashboard.html", trailers=trailers, stats=stats)

# --- API : données en JSON (pour les graphiques) ---
@app.route("/api/trailers")
def api_trailers():
    donnees = charger_donnees()
    return jsonify(donnees["trailers"])

# --- Lancement de l'application ---
if __name__ == "__main__":
    print("=" * 50)
    print("  Tableau de bord lancé !")
    print("  Ouvrez : http://localhost:5000")
    print("=" * 50)
    app.run(debug=True, port=5000)
