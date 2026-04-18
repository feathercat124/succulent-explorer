import json
import urllib.request
from pathlib import Path

DATA_FILE = Path("data/succulents.json")

def test_image_url(url, name):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req, timeout=10)
        status = response.status
        content_type = response.headers.get('Content-Type', '')
        
        if status == 200 and 'image' in content_type:
            print(f"✅ {name}: WORKING - {content_type}")
            return True
        else:
            print(f"❌ {name}: FAILED - Status {status}, Type {content_type}")
            return False
    except Exception as e:
        print(f"❌ {name}: ERROR - {str(e)}")
        return False

with DATA_FILE.open("r", encoding="utf-8") as file:
    succulents = json.load(file)

print("Testing image URLs...\n")
working_count = 0
for plant in succulents:
    name = plant.get("name", "Unknown")
    url = plant.get("image_url", "")
    if test_image_url(url, name):
        working_count += 1
    print()

print(f"\n{'='*50}")
print(f"Summary: {working_count}/{len(succulents)} images working")
print(f"{'='*50}")
