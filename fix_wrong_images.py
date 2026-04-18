import urllib.request
from pathlib import Path

images_dir = Path("static/images")

# More accurate/specific succulent images
replacements = {
    "Aloe Vera": {
        "url": "https://images.pexels.com/photos/4750270/pexels-photo-4750270.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "aloe-vera.jpg",
        "backup_url": "https://images.pexels.com/photos/4505171/pexels-photo-4505171.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    "String of Pearls": {
        "url": "https://images.pexels.com/photos/6208086/pexels-photo-6208086.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "string-of-pearls.jpg",
        "backup_url": "https://images.pexels.com/photos/7084309/pexels-photo-7084309.jpeg?auto=compress&cs=tinysrgb&w=600"
    },
    "Panda Plant": {
        "url": "https://images.pexels.com/photos/4503269/pexels-photo-4503269.jpeg?auto=compress&cs=tinysrgb&w=600",
        "filename": "panda-plant.jpg",
        "backup_url": "https://images.pexels.com/photos/7441106/pexels-photo-7441106.jpeg?auto=compress&cs=tinysrgb&w=600"
    }
}

def download_image(url, filepath, name):
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        response = urllib.request.urlopen(req, timeout=15)
        
        if response.status == 200:
            data = response.read()
            if len(data) > 5000:
                with open(filepath, 'wb') as f:
                    f.write(data)
                print(f"✅ {name}: Downloaded {len(data):,} bytes")
                return True
            else:
                print(f"❌ {name}: File too small")
                return False
        return False
    except Exception as e:
        print(f"❌ {name}: {str(e)}")
        return False

print("Downloading corrected succulent images...\n")

for name, info in replacements.items():
    filepath = images_dir / info["filename"]
    print(f"Trying {name}...")
    
    # Try primary URL
    if download_image(info["url"], filepath, name):
        if filepath.exists() and filepath.stat().st_size > 5000:
            print(f"   ✓ Saved: {filepath} ({filepath.stat().st_size:,} bytes)\n")
            continue
    
    # Try backup URL if primary fails
    print(f"   Trying backup URL for {name}...")
    if download_image(info["backup_url"], filepath, name):
        if filepath.exists() and filepath.stat().st_size > 5000:
            print(f"   ✓ Saved: {filepath} ({filepath.stat().st_size:,} bytes)\n")

print("\n✅ Corrected images downloaded!")
