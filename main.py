import json
import ezdxf
from ezdxf import layouts
import cleanFile
import getlength



def main():

    layers = []
    surface_brute = 0.0
    surface_ouverture = 0.0

    cleanFile.sanitize_dxf_lwpolyline("test_facade.dxf", "file/facade_clean.dxf")

    # Étape 2 : lecture normale par ezdxf
    doc = ezdxf.readfile("file/facade_clean.dxf")
    msp = doc.modelspace()

    for e in msp:
        if e.dxftype() in ("LWPOLYLINE", "POLYLINE"):
            try:
                sides = getlength.get_rectangle_side_lengths(e)
            except (TypeError, ValueError):
                continue

            width = max(sides)
            height = min(sides)

            surface = width * height

            layers.append({
                "layer": e.dxf.layer,
                "surface": surface
            })

    for layer in layers:
        if layer["layer"] == "FACADE_EXT":

            surface_brute += layer["surface"]
        elif layer["layer"] == "OUVERTURES":
            surface_ouverture += layer["surface"]

    result = {
        "surface_brute_m2": surface_brute,
        "surface_ouverture_m2": surface_ouverture,
        "surface_nette_m2": surface_brute - surface_ouverture,
    }

    # Créer le fichier JSON
    with open("result.json", "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    print("Fichier JSON créé !")

if __name__ == "__main__":
    main()