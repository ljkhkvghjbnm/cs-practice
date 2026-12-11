
import json


def csv_to_records(text: str) -> list[dict]:
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return []
    headers = [h.strip() for h in lines[0].split(",")]
    records = []
    for line in lines[1:]:
        values = [v.strip() for v in line.split(",")]
        if len(values) < len(headers):
            values += [""] * (len(headers) - len(values))
        records.append(dict(zip(headers, values)))
    return records


def _convert(value: str):
    v = value.strip()
    if v.lower() in ("true", "yes"):
        return True
    if v.lower() in ("false", "no"):
        return False
    num_str = v.replace(",", ".")
    if num_str.lstrip("-").isdigit():
        return int(num_str)
    try:
        return float(num_str)
    except ValueError:
        pass
    return v


def parse_settings(lines: list[str]) -> dict:
    settings = {}
    current_list_key = None
    for line in lines:
        line = line.split("#", 1)[0]
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("- "):
            if current_list_key is not None:
                settings[current_list_key].append(_convert(stripped[2:]))
            continue
        if ":" in stripped:
            key, _, value = stripped.partition(":")
            key = key.strip()
            value = value.strip()
            if value == "":
                settings[key] = []
                current_list_key = key
            else:
                settings[key] = _convert(value)
                current_list_key = None
    return settings


def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    merged = []
    for row in rows:
        extra_entry = extra.get(row.get(key), {})
        merged.append({**extra_entry, **row})
    return merged


def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)