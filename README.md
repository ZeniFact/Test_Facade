

### Approche technique

- Au départ, la lecture du fichier DXF échouait : ezdxf ne pouvait pas interpréter correctement les entités `LWPOLYLINE`, car les balises `AcDbEntity` et `AcDbPolyline` étaient manquantes.
- J’ai donc mis en place un prétraitement du fichier DXF qui ajoute automatiquement ces balises après chaque occurrence de `LWPOLYLINE`.
- Une fois le fichier “nettoyé”, ezdxf peut lire le DXF sans erreur et je peux détecter chaque rectangle présent dans le plan.
- Pour chaque rectangle, je récupère les sommets, puis je calcule la distance entre les points consécutifs afin d’obtenir la longueur de chaque côté.
- À partir de ces longueurs, je calcule la surface en m² (façade et ouvertures), puis je génère un objet JSON contenant les surfaces brute, d’ouverture et nette.


Temps passé sur le script environ 1h30
