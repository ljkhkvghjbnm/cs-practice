
import json

def csv_to_records(text: str) -> list[dict]:
    lines = [l for l in text.splitlines() if l.strip()]
    if not lines:
        return []
    headers = lines[0].split(",")
    return [dict(zip(headers, line.split(","))) for line in lines[1:]]

def _to_type(v: str):
    v = v.strip()
    if v.lower() in ("true", "yes"):
        return True
    if v.lower() in ("false", "no"):
        return False
    try:
        return int(v)
    except ValueError:
        pass
    try:
        return float(v)
    except ValueError:
        pass
    return v

def parse_settings(lines: list[str]) -> dict:
    res, key_list = {}, None
    for line in lines:
        line = line.split("#", 1)[0]
        s = line.strip()
        if not s:
            continue
        if s.startswith("- "):
            if key_list is not None:
                res[key_list].append(_to_type(s[2:]))
            continue
        if ":" in s:
            k, _, v = s.partition(":")
            k, v = k.strip(), v.strip()
            if not v:
                res[k] = []
                key_list = k
            else:
                res[k] = _to_type(v)
                key_list = None
    return res

def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    return [{**extra.get(r.get(key), {}), **r} for r in rows]

def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)