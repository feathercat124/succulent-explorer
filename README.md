# Succulent Explorer (Kid-Friendly Python Website)

A simple website for kids to learn about succulent plants with images, fun facts, and a search box.

## What you'll build

- A title and welcome message
- Plant cards with image + fact
- A search box to find plants quickly

## 1) Install Python

Install Python 3.11+ from [python.org downloads](https://www.python.org/downloads/)

## 2) Open this project folder in VS Code

Folder should contain:

- `app.py`
- `requirements.txt`
- `data/succulents.json`

## 3) Install packages

Open Terminal in VS Code and run:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 4) Run the website locally

```bash
streamlit run app.py
```

Then open the local URL shown in terminal (usually [http://localhost:8501](http://localhost:8501)).

## 5) Edit your plants

Open `data/succulents.json` and change or add plants.

Each plant needs:

- `name`
- `fact`
- `image_url`

Example item:

```json
{
  "name": "Moon Cactus",
  "fact": "A colorful cactus made by grafting two plants together.",
  "image_url": "https://example.com/my-cactus.jpg"
}
```

## 6) How search works

- Type a word in the search box.
- The app checks both plant name and fact.
- Matching cards stay visible.

## 7) Publish online (Streamlit Community Cloud)

1. Create a GitHub repo and upload these files.
2. Go to [Streamlit Community Cloud](https://share.streamlit.io/)
3. Click **New app**.
4. Select your repo and set main file to `app.py`.
5. Click **Deploy**.

Now you can share your website link.

## Mini teaching plan (for a 10-year-old)

1. Run app first (see result quickly)
2. Change one plant name
3. Change one fact
4. Change one image URL
5. Add one brand-new plant
6. Test search words

This keeps coding fun and easy.
