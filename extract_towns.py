import json
from pathlib import Path
import re


def main():
    lang = "ja-Hira"
    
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
        # has_kannada = bool(re.search(r"[\u0C80-\u0CFF]", name))
        # has_malayalam = bool(re.search(r"[\u0D00-\u0D7F]", name))
        # has_punjabi = bool(re.search(r"[\u0A00-\u0A7F]", name))
        # has_odia = bool(re.search(r"[\u0B00-\u0B7F]", name))
        # has_gujarati = bool(re.search(r"[\u0A80-\u0AFF]", name))
        # has_korean = bool(re.search(r"[\uAC00-\uD7AF]", name))
        # has_telugu = bool(re.search(r"[\u0C00-\u0C7F]", name))
        # has_sinhala = bool(re.search(r"[\u0D80-\u0DFF]", name))
        # has_greek = bool(re.search(r"[Α-Ωα-ω]", name))
        # has_arabic = bool(re.search(r"[\u0600-\u06FF]", name))
        # has_khmer = bool(re.search(r"[\u1780-\u17FF]", name))
        # has_lao = bool(re.search(r"[\u0E80-\u0EFF]", name))
        has_japanese = bool(re.search(r"[\u3040-\u30FF\u4E00-\u9FBF]", name))
        
        
        has_latin = bool(re.search(r"[A-Za-z]", name))        
        nameEN = tags.get("name:en") if "name:en" in tags else (name if has_latin else "")
        nameLang = tags.get(f"name:{lang}") if f"name:{lang}" in tags else (name if has_japanese else "")
                
        if nameEN and nameLang:
            towns.append({
                "link": f"https://www.google.com/maps/place/{el.get('lat')},{el.get('lon')}",
                "name": nameEN,
                "name_lang": nameLang
                , **({'alt_name': tags.get('alt_name:en')} if tags.get('alt_name:en') else {})
            })

    out = Path(__file__).parent / f"{lang}.json"
    out.write_text(json.dumps(towns, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
