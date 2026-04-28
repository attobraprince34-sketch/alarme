# ALARME

Un petit script Python Windows qui déclenche une alarme à l'heure choisie.

## Prérequis

- Python 3.x
- Windows
- Le module Python `pyttsx3`

## Installation

Ouvre un terminal dans le dossier du projet et installe la dépendance :

```powershell
pip install pyttsx3
```

## Utilisation

Lance le script :

```powershell
python app.py
```

Le programme demande une heure au format `HH:MM:SS`.

Exemple d’entrée :

```text
14:30:00
```

Quand l’heure demandée est atteinte, le script :

- annonce vocalement « il est l'heure »
- joue plusieurs bips avec `winsound`

## Remarques

- Le script attend en boucle jusqu’à l’heure de l’alarme.
- Si tu veux tester rapidement, saisis une heure proche de l’heure actuelle.
