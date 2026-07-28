import json
import requests

API_URL = "https://service.manisasu.gov.tr/api/web/water-interruptions"

HEADERS = {
    "Accept": "application/json",
    "Origin": "https://www.manisasu.gov.tr",
    "Referer": "https://www.manisasu.gov.tr/",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Safari/537.36",
}


def get_outages():
    response = requests.get(API_URL, headers=HEADERS, timeout=30)
    response.raise_for_status()

    outages = []
    for item in response.json():
        neighborhoods = [
            m.strip()
            for m in item.get("MAHALLE_ADI", "").split(",")
            if m.strip()
        ]
        outages.append({
            "city": "Manisa",
            "district": item.get("ILCE", ""),
            "neighborhoods": neighborhoods,
            "description": item.get("MESAJ", ""),
            "start": item.get("BASLANGIC", ""),
            "end": None if item.get("BITIS", "").upper() == "BELİRSİZ" else item.get("BITIS", ""),
            "indefinite": item.get("SURESIZ") == "1",
        })
    return outages


if __name__ == "__main__":
    data = get_outages()

    output = {
        "count": len(data),
        "data": data,
    }

    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(output, f, ensure_ascii=False, indent=2)

    print(f"Process completed. {len(data)} records parsed.")
