import json
from pathlib import Path
import re


def main():
    lang = "el"
    
    p = Path(__file__).parent / "interpreter.json"
    data = json.loads(p.read_text(encoding="utf-8"))

    towns = []
    for el in data.get("elements", []):
        if el.get("type") != "node":
            continue
        tags = el.get("tags") or {}
        if tags.get("place") != "town" and tags.get("place") != "city":
            continue
        
        name = tags.get("name") or ""
        # has_bengali = any("\u0980" <= ch <= "\u09FF" for ch in name)
        # has_hindi = any("\u0900" <= ch <= "\u097F" for ch in name)
        # has_cyrillic = bool(re.search(r"[А-Яа-я]", name))
        # has_thai = bool(re.search(r"[\u0E00-\u0E7F]", name))
        # has_tamil = bool(re.search(r"[\u0B80-\u0BFF]", name))
        # has_korean = bool(re.search(r"[\uAC00-\uD7AF]", name))
        # has_telugu = bool(re.search(r"[\u0C00-\u0C7F]", name))
        has_greek = bool(re.search(r"[Α-Ωα-ω]", name))

        has_latin = bool(re.search(r"[A-Za-z]", name))        
        nameEN = tags.get("name:en") if "name:en" in tags else (name if has_latin else "")
        nameLang = tags.get(f"name:{lang}") if f"name:{lang}" in tags else (name if has_greek else "")
                
        if nameEN and nameLang:
            towns.append({
                "link": f"https://www.google.com/maps/place/{el.get('lat')},{el.get('lon')}",
                "name": nameEN,
                "name_lang": nameLang
                , **({'alt_name': tags.get('alt_name:en')} if tags.get('alt_name:en') else {})
            })

    out = Path(__file__).parent / "towns.json"
    out.write_text(json.dumps(towns, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
