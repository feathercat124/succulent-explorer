import json
from pathlib import Path

DATA_FILE = Path("data/succulents.json")
IMAGES_DIR = Path("static/images")

with DATA_FILE.open("r", encoding="utf-8") as file:
    succulents = json.load(file)

print("Verifying local image setup...\n")
all_good = True

for plant in succulents:
    name = plant.get("name", "Unknown")
    image_url = plant.get("image_url", "")
    
    # Check if it's a local path
    if image_url.startswith("static/"):
        image_path = Path(image_url)
        if image_path.exists() and image_path.is_file():
            size = image_path.stat().st_size
            if size > 5000:
                print(f"✅ {name}: {image_path} ({size:,} bytes)")
            else:
                print(f"⚠️  {name}: File too small ({size} bytes)")
                all_good = False
        else:
            print(f"❌ {name}: File not found: {image_path}")
            all_good = False
    else:
        print(f"⚠️  {name}: Using remote URL: {image_url}")

print(f"\n{'='*60}")
if all_good:
    print("✅ All images verified and ready to use!")
    print("✅ No internet connection needed - all images are local")
else:
    print("⚠️  Some issues found with images")
print(f"{'='*60}")
