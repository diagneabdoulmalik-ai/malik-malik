#!/usr/bin/env python3
"""Script pour afficher la météo actuelle via l'API Open-Meteo (sans clé API)."""

import urllib.request
import json
import sys

VILLES = {
    "dakar": (14.6937, -17.4441),
    "paris": (48.8566, 2.3522),
    "new york": (40.7128, -74.0060),
    "london": (51.5074, -0.1278),
}

CODES_METEO = {
    0: "Ciel dégagé",
    1: "Principalement dégagé",
    2: "Partiellement nuageux",
    3: "Couvert",
    45: "Brouillard",
    48: "Brouillard givrant",
    51: "Bruine légère",
    53: "Bruine modérée",
    55: "Bruine dense",
    61: "Pluie légère",
    63: "Pluie modérée",
    65: "Pluie forte",
    71: "Neige légère",
    73: "Neige modérée",
    75: "Neige forte",
    80: "Averses légères",
    81: "Averses modérées",
    82: "Averses violentes",
    95: "Orage",
    99: "Orage avec grêle",
}


def get_meteo(lat, lon):
    url = (
        f"https://api.open-meteo.com/v1/forecast"
        f"?latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weather_code"
        f"&wind_speed_unit=kmh&timezone=auto"
    )
    req = urllib.request.Request(url, headers={"User-Agent": "meteo-script/1.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read())


def afficher_meteo(ville, lat, lon):
    data = get_meteo(lat, lon)
    c = data["current"]
    code = c["weather_code"]
    desc = CODES_METEO.get(code, f"Code {code}")
    print(f"\n=== Météo à {ville.title()} ===")
    print(f"  Conditions   : {desc}")
    print(f"  Température  : {c['temperature_2m']} °C")
    print(f"  Humidité     : {c['relative_humidity_2m']} %")
    print(f"  Vent         : {c['wind_speed_10m']} km/h")
    print(f"  Heure locale : {c['time']}")


def main():
    ville = " ".join(sys.argv[1:]).lower() if len(sys.argv) > 1 else "dakar"
    if ville not in VILLES:
        print(f"Ville inconnue : '{ville}'")
        print(f"Villes disponibles : {', '.join(VILLES)}")
        sys.exit(1)
    lat, lon = VILLES[ville]
    afficher_meteo(ville, lat, lon)


if __name__ == "__main__":
    main()
