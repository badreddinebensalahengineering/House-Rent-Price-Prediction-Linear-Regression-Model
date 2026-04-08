import os
import pickle

import pandas as pd
from django.shortcuts import render


model_path = os.path.join(os.path.dirname(__file__), "model", "model.pkl")
with open(model_path, "rb") as f:
    model = pickle.load(f)


def home(request):
    prediction = None
    error = None
    values = {
        "bhk": request.POST.get("bhk", ""),
        "size": request.POST.get("size", ""),
        "bathroom": request.POST.get("bathroom", ""),
        "rent": request.POST.get("rent", ""),
    }

    if request.method == "POST":
        try:
            features = {
                "BHK": float(values["bhk"]),
                "Size": float(values["size"]),
                "Bathroom": float(values["bathroom"]),
                "Rent": float(values["rent"]),
            }
            input_frame = pd.DataFrame([features])
            prediction = float(model.predict(input_frame)[0])
        except (TypeError, ValueError):
            error = "Veuillez saisir des valeurs numeriques valides dans tous les champs."
        except Exception:
            error = "La prediction a echoue. Verifiez le modele et les donnees saisies."

    context = {
        "prediction": prediction,
        "error": error,
        "values": values,
    }
    return render(request, "index.html", context)
