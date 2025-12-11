import math
import ezdxf

def distance_2d(p1, p2):
    return math.hypot(p2[0] - p1[0], p2[1] - p1[1])

def get_rectangle_side_lengths(entity):
    
    if entity.dxftype() == "LWPOLYLINE":
        points = [tuple(v[0:2]) for v in entity]
        is_closed = bool(entity.closed)
    elif entity.dxftype() == "POLYLINE" and entity.is_2d_polyline:
        points = [(v.dxf.location.x, v.dxf.location.y) for v in entity.vertices]
        is_closed = entity.is_closed
    else:
        raise TypeError("L'entité n'est pas une polyline 2D compatible.")

    if len(points) != 4:
        raise ValueError(f"Pas 4 sommets (len={len(points)}), ce n'est probablement pas un rectangle.")

    if is_closed and points[0] == points[-1]:
        points = points[:-1]

    if len(points) != 4:
        raise ValueError("Impossible d'identifier 4 sommets distincts pour le rectangle.")

    side_lengths = []
    for i in range(len(points)):
        p1 = points[i]
        p2 = points[(i + 1) % len(points)]
        side_lengths.append(distance_2d(p1, p2))

    return side_lengths  # [côté1, côté2, côté3, côté4]