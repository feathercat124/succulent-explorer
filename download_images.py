import json
import urllib.request
from pathlib import Path

# Create images directory
images_dir = Path("static/images")
images_dir.mkdir(parents=True, exist_ok=True)

# Real verified succulent image URLs from reliable sources
image_mappings = {
    "Aloe Vera": {
        "url": "https://images.pexels.com/photos/3076899/pexels-photo-3076899.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "aloe-vera.jpg"
    },
    "Jade Plant": {
        "url": "https://images.pexels.com/photos/2132240/pexels-photo-2132240.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "jade-plant.jpg"
    },
    "Zebra Haworthia": {
        "url": "https://images.pexels.com/photos/1903965/pexels-photo-1903965.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "zebra-haworthia.jpg"
    },
    "Echeveria": {
        "url": "https://images.pexels.com/photos/1407305/pexels-photo-1407305.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "echeveria.jpg"
    },
    "Burro's Tail": {
        "url": "https://images.pexels.com/photos/3125195/pexels-photo-3125195.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "burros-tail.jpg"
    },
    "Snake Plant": {
        "url": "https://images.pexels.com/photos/2123482/pexels-photo-2123482.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "snake-plant.jpg"
    },
    "String of Pearls": {
        "url": "https://images.pexels.com/photos/4425458/pexels-photo-4425458.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "string-of-pearls.jpg"
    },
    "Panda Plant": {
        "url": "https://images.pexels.com/photos/6913493/pexels-photo-6913493.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "panda-plant.jpg"
    }
}

def download_image(url, filepath, name):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req, timeout=15)
        
        if response.status == 200:
            data = response.read()
            if len(data) > 5000:  # At least 5KB to be a real image
                with open(filepath, 'wb') as f:
                    f.write(data)
                print(f"✅ {name}: Downloaded {len(data)} bytes -> {filepath}")
                return True
            else:
                print(f"❌ {name}: File too small ({len(data)} bytes)")
                return False
        else:
            print(f"❌ {name}: HTTP {response.status}")
            return False
    except Exception as e:
        print(f"❌ {name}: {str(e)}")
        return False

print("Downloading real succulent images...\n")
success_count = 0
new_succulents = []

for name, info in image_mappings.items():
    filepath = images_dir / info["filename"]
    if download_image(info["url"], filepath, name):
        success_count += 1
        # Verify file exists and has content
        if filepath.exists() and filepath.stat().st_size > 5000:
            print(f"   ✓ Verified: {filepath} ({filepath.stat().st_size} bytes)\n")

print(f"\n{'='*60}")
print(f"Downloaded: {success_count}/{len(image_mappings)} images")
print(f"{'='*60}")

# Now update JSON to use local paths
DATA_FILE = Path("data/succulents.json")
with DATA_FILE.open("r", encoding="utf-8") as file:
    succulents = json.load(file)

for plant in succulents:
    name = plant["name"]
    if name in image_mappings:
        plant["image_url"] = f"static/images/{image_mappings[name]['filename']}"

with DATA_FILE.open("w", encoding="utf-8") as file:
    json.dump(succulents, file, indent=2)

print("\n✅ Updated data/succulents.json with local image paths")
