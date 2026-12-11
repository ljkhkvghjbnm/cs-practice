
import json

def csv_to_records(csv_string):
    if not csv_string.strip():
        return 
    
    lines = csv_string.strip().split('\n')
    if not lines:
        return 
    
    headers = [h.strip() for h in lines.split(',')]
    records = 
    
    for line in lines[1:]:
        if not line.strip():
            continue
        values = [v.strip() for v in line.split(',')]
        record = {headers[i]: values[i] for i in range(len(headers))}
        records.append(record)
    
    return records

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

def parse_settings(lines):
    settings = {}
    
    for line in lines:
        line = line.strip()
       
        if not line or line.startswith('#'):
            continue
        
        if ':' not in line:
            continue
            
        key, value = line.split(':', 1)
        key = key.strip()
        value = value.strip()
        
        if value.lower() == 'true':
            settings[key] = True
        elif value.lower() == 'false':
            settings[key] = False
        else:
           
            try:
                num_str = value.replace(',', '.')
                if '.' in num_str or num_str.isdigit():
                    settings[key] = float(num_str) if '.' in num_str else int(num_str)
                    continue
            except ValueError:
                pass
            settings[key] = value
    
    return settings

def merge_by_key(rows: list[dict], extra: dict, key: str = "id") -> list[dict]:
    return [{**extra.get(r.get(key), {}), **r} for r in rows]

def records_to_json(records: list[dict]) -> str:
    return json.dumps(records, ensure_ascii=False, indent=2, sort_keys=True)