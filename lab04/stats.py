from typing import List, Dict

def parse_record(line: str) -> Dict[str, any]:
  
    parts = line.split(";")
    
   
    if len(parts) != 3:
        raise ValueError(f"Неверное количество полей: ожидается 3, найдено {len(parts)}")
    
    city, temp_str, date = parts
    
    if not city.strip():
        raise ValueError("Город не может быть пустым")
    if not date.strip():
        raise ValueError("Дата не может быть пустой")
    
    try:
        temp = float(temp_str)
    except ValueError:
        raise ValueError(f"Температура не является числом: '{temp_str}'")
    
    return {
        "city": city.strip(),
        "temperature": temp,
        "date": date.strip()
    }


def read_valid(lines: List[str]) -> List[Dict[str, any]]:
 
    valid_records = []
    
    for line in lines:
        if not line.strip():
            continue
        
        try:
            record = parse_record(line)
            valid_records.append(record)
        except ValueError:
            continue
    
    return valid_records


def average_by_city(records: List[Dict[str, any]]) -> Dict[str, float]:
   
    total = {}
    count = {}
    
    for r in records:
        city = r["city"]
        temp = r["temperature"]
        
        total[city] = total.get(city, 0.0) + temp
        count[city] = count.get(city, 0) + 1
    
    averages = {}
    for city in total:
        averages[city] = round(total[city] / count[city], 1)
    
    return averages


def warmest_city(records: List[Dict[str, any]]) -> str:
    averages = average_by_city(records)

    max_avg = max(averages.values())

    candidates = [city for city, avg in averages.items() if avg == max_avg]

    return sorted(candidates)[0]
