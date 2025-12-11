from pathlib import Path

def sanitize_dxf_lwpolyline(input_path: str, output_path: str) -> None:
    input_path = Path(input_path)
    output_path = Path(output_path)

    text = input_path.read_text(encoding="utf-8", errors="ignore")
    lines = text.splitlines()

    i = 0
    while i < len(lines) - 1:
        
        if lines[i].strip() == "0" and lines[i+1].strip().upper() == "LWPOLYLINE":
            
            ent_start = i
            j = i + 2

            while j < len(lines) and lines[j].strip() != "0":
                j += 1
            ent_end = j 

            has_acdbpolyline = False
            k = ent_start + 2
            while k < ent_end - 1:
                if lines[k].strip() == "100" and lines[k+1].strip() == "AcDbPolyline":
                    has_acdbpolyline = True
                    break
                k += 2

            if not has_acdbpolyline:
                k = ent_start + 2
                first_90_index = None
                while k < ent_end:
                    if lines[k].strip() == "90":
                        first_90_index = k
                        break
                    k += 2

                insert_pos = first_90_index if first_90_index is not None else ent_end

                to_insert = ["100", "AcDbEntity", "100", "AcDbPolyline"]
                lines[insert_pos:insert_pos] = to_insert

                i = insert_pos + len(to_insert)
                continue 

        i += 1

    # On écrit le fichier corrigé
    output_path.write_text("\n".join(lines), encoding="utf-8")