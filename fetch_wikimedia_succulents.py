import json
import re
import urllib.parse
import urllib.request
from pathlib import Path

DATA_FILE = Path("data/succulents.json")
IMAGE_DIR = Path("static/images")

PLANT_TITLES = {
    "Aloe Vera": "Aloe vera",
    "Jade Plant": "Crassula ovata",
    "Zebra Haworthia": "Haworthiopsis attenuata",
    "Echeveria": "Echeveria elegans",
    "Burro's Tail": "Sedum morganianum",
    "Snake Plant": "Dracaena trifasciata",
    "String of Pearls": "Curio rowleyanus",
    "Panda Plant": "Kalanchoe tomentosa",
}

FALLBACK_IMAGE_URLS = {
    "Snake Plant": "https://upload.wikimedia.org/wikipedia/commons/e/e8/Sansevieria_trifasciata_Orchid_house_UCBG.jpg",
    "String of Pearls": "https://upload.wikimedia.org/wikipedia/commons/4/49/Senecio_rowleyanus02.jpg",
    "Panda Plant": "https://upload.wikimedia.org/wikipedia/commons/2/25/Kalanchoe_tomentosa1.jpg",
}


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def fetch_json(url: str) -> dict:
    request = urllib.request.Request(url, headers={"User-Agent": "succulent-kids-site/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return json.loads(response.read().decode("utf-8"))


def resolve_image_url(page_title: str) -> str | None:
    encoded_title = urllib.parse.quote(page_title)
    page_url = (
        "https://commons.wikimedia.org/w/api.php"
        f"?action=query&format=json&titles={encoded_title}"
        "&prop=pageimages&piprop=original"
    )
    page_json = fetch_json(page_url)
    pages = page_json.get("query", {}).get("pages", {})

    for page_data in pages.values():
        original = page_data.get("original", {})
        image_source = original.get("source")
        if image_source:
            return image_source

    fallback_url = (
        "https://commons.wikimedia.org/w/api.php"
        f"?action=query&format=json&titles={encoded_title}"
        "&prop=images&imlimit=20"
    )
    fallback_json = fetch_json(fallback_url)
    fallback_pages = fallback_json.get("query", {}).get("pages", {})

    file_title = None
    for page_data in fallback_pages.values():
        images = page_data.get("images", [])
        for image in images:
            title = image.get("title", "")
            lower = title.lower()
            if lower.endswith((".jpg", ".jpeg", ".png", ".webp")) and "icon" not in lower:
                file_title = title
                break
        if file_title:
            break

    if not file_title:
        return None

    file_encoded = urllib.parse.quote(file_title)
    info_url = (
        "https://commons.wikimedia.org/w/api.php"
        f"?action=query&format=json&titles={file_encoded}"
        "&prop=imageinfo&iiprop=url"
    )
    info_json = fetch_json(info_url)
    info_pages = info_json.get("query", {}).get("pages", {})
    for info_page in info_pages.values():
        image_info = info_page.get("imageinfo", [])
        if image_info and image_info[0].get("url"):
            return image_info[0]["url"]

    return None


def get_extension(url: str) -> str:
    lower = urllib.parse.urlparse(url).path.lower()
    if lower.endswith(".png"):
        return ".png"
    if lower.endswith(".webp"):
        return ".webp"
    return ".jpg"


def download_image(url: str, destination_no_ext: Path) -> Path | None:
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "succulent-kids-site/1.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            content_type = response.headers.get("Content-Type", "")
            if "image" not in content_type:
                return None
            data = response.read()

        extension = get_extension(url)
        if "png" in content_type:
            extension = ".png"
        elif "webp" in content_type:
            extension = ".webp"
        elif "jpeg" in content_type or "jpg" in content_type:
            extension = ".jpg"

        destination = destination_no_ext.with_suffix(extension)
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        if destination.exists() and destination.stat().st_size > 5_000:
            return destination
        return None
    except Exception:
        return None


def main() -> None:
    with DATA_FILE.open("r", encoding="utf-8") as file:
        succulents = json.load(file)

    IMAGE_DIR.mkdir(parents=True, exist_ok=True)

    success = 0
    for plant in succulents:
        common_name = plant.get("name", "")
        wiki_title = PLANT_TITLES.get(common_name)

        if not wiki_title:
            print(f"⚠️ Skipping {common_name}: no mapping")
            continue

        image_url = resolve_image_url(wiki_title)
        if not image_url:
            image_url = FALLBACK_IMAGE_URLS.get(common_name)

        if not image_url:
            print(f"❌ {common_name}: no Wikimedia image found")
            continue

        image_path_base = IMAGE_DIR / slugify(common_name)
        downloaded_path = download_image(image_url, image_path_base)
        if downloaded_path:
            plant["image_url"] = str(downloaded_path).replace("\\", "/")
            plant["source_page"] = f"https://commons.wikimedia.org/wiki/{urllib.parse.quote(wiki_title.replace(' ', '_'))}"
            success += 1
            print(f"✅ {common_name}: {downloaded_path}")
        else:
            print(f"❌ {common_name}: failed download")

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(succulents, file, indent=2)

    print(f"\nDone: {success}/{len(succulents)} images updated from Wikimedia.")


if __name__ == "__main__":
    main()
