import base64
import html
import json
import math
import mimetypes
from pathlib import Path

import streamlit as st

DATA_FILE = Path("data/succulents.json")

SCIENTIFIC_TO_COMMON = {
    "Agave americana": "Century Plant",
    "Agave attenuata": "Fox Tail Agave",
    "Agave parryi": "Parry's Agave",
    "Agave victoriae-reginae": "Queen Victoria Agave",
    "Agave desmettiana": "Smooth Agave",
    "Agave potatorum": "Butterfly Agave",
    "Agave filifera": "Thread Agave",
    "Aloe aristata": "Lace Aloe",
    "Aloe brevifolia": "Short-Leaf Aloe",
    "Aloe humilis": "Spider Aloe",
    "Aloe polyphylla": "Spiral Aloe",
    "Astrophytum asterias": "Star Cactus",
    "Astrophytum ornatum": "Ornate Star Cactus",
    "Astrophytum myriostigma": "Bishop's Cap",
    "Opuntia microdasys": "Bunny Ear Cactus",
    "Opuntia basilaris": "Beavertail Cactus",
    "Opuntia engelmannii": "Engelmann's Prickly Pear",
    "Opuntia ficus-indica": "Indian Fig Opuntia",
    "Ferocactus latispinus": "Devil's Tongue Barrel",
    "Parodia magnifica": "Ball Cactus",
    "Mammillaria spinosissima": "Red-Headed Irishman",
    "Mammillaria hahniana": "Old Lady Cactus",
    "Rebutia fiebrigii": "Fiebig's Crown Cactus",
    "Echinopsis chamaecereus": "Golden Rat Tail Cactus",
    "Gymnocalycium mihanovichii": "Moon Cactus",
    "Cereus peruvianus": "Peruvian Apple Cactus",
    "Disocactus anguliger": "Fishbone Cactus",
    "Epiphyllum oxypetalum": "Queen of the Night",
    "Hatiora gaertneri": "Easter Cactus",
    "Rhipsalis baccifera": "Mistletoe Cactus",
    "Ceropegia woodii": "String of Hearts",
    "Crassula muscosa": "Watch Chain",
    "Crassula perforata": "String of Buttons",
    "Crassula tetragona": "Miniature Pine Tree",
    "Crassula arborescens": "Silver Dollar Plant",
    "Crassula capitella": "Campfire Plant",
    "Crassula pellucida": "Calico Kitten",
    "Haworthia fasciata": "Zebra Haworthia",
    "Haworthia limifolia": "Fairy Washboard",
    "Haworthia cooperi": "Window Haworthia",
    "Haworthia truncata": "Horse's Teeth Haworthia",
    "Haworthia cymbiformis": "Shark's Tooth Aloe",
    "Gasteria bicolor": "Ox Tongue",
    "Gasteria carinata": "Knobbled Gasteria",
    "Gasteria ellaphieae": "Ellaphie's Gasteria",
    "Pachyphytum oviferum": "Moonstone Plant",
    "Pachyphytum hookeri": "Little Jewel",
    "Pachyveria glauca": "Ghost Plant",
    "Graptopetalum paraguayense": "Mother of Pearl Plant",
    "Sedum spurium": "Dragon's Blood",
    "Sedum dasyphyllum": "Blue Tears",
    "Sedum pachyphyllum": "Jelly Beans",
    "Sedum praealtum": "Golden Stonecrop",
    "Sedum nussbaumerianum": "Plum Stonecrop",
    "Sedum reflexum": "Blue Spruce Stonecrop",
    "Sedum album": "White Stonecrop",
    "Sempervivum tectorum": "Common Houseleek",
    "Sempervivum arachnoideum": "Cobweb Houseleek",
    "Sempervivum montanum": "Mountain Houseleek",
    "Cotyledon orbiculata": "Pig's Ear",
    "Cotyledon undulata": "Silver Dollar Plant",
    "Cotyledon tomentosa": "Panda Plant",
    "Orostachys malacophylla": "Chinese Dunce Cap",
    "Orostachys spinosa": "Spiny Orostachys",
    "Kalanchoe blossfeldiana": "Flaming Katy",
    "Kalanchoe beharensis": "Panda Plant",
    "Kalanchoe fedtschenkoi": "Lavender Scallops",
    "Kalanchoe daigremontiana": "Mother of Thousands",
    "Kalanchoe luciae": "Paddle Plant",
    "Euphorbia tirucalli": "Pencil Cactus",
    "Euphorbia milii": "Crown of Thorns",
    "Euphorbia trigona": "African Milk Tree",
    "Euphorbia ingens": "Candelabra Tree",
    "Euphorbia leuconeura": "Madagascar Jewel",
    "Euphorbia lactea": "Candelabra Spurge",
    "Euphorbia flanaganii": "Dragon Bones",
    "Euphorbia grandicornis": "Cow's Horn",
    "Adenium obesum": "Desert Rose",
    "Pachypodium lamerei": "Madagascar Palm",
    "Senecio rowleyanus": "String of Pearls",
    "Senecio barbertonicus": "Succulent Senecio",
    "Senecio serpens": "Blue Chalksticks",
    "Aeonium haworthii": "Pinwheel",
    "Aeonium undulatum": "Undulate Aeonium",
    "Aeonium canariense": "Canary Island Aeonium",
    "Beaucarnea recurvata": "Ponytail Palm",
    "Adromischus cristatus": "Key Lime Pie",
    "Adromischus cooperi": "Silver Squat",
    "Fenestraria rhopalophylla": "Baby Toes",
    "Lithops karasmontana": "Living Stone",
    "Lithops lesliei": "Living Stone",
    "Lithops aucampiae": "Living Stone",
    "Conophytum calculus": "Button Plant",
    "Pleiospilos nelii": "Split Rock",
    "Echeveria runyonii": "Painted Lady",
    "Echeveria setosa": "Mexican Firecracker",
    "Echeveria lola": "Lola",
    "Agave bracteosa": "Snake Crown Agave",
    "Hoya kerrii": "Sweetheart Plant",
    "Hoya carnosa": "Wax Plant"
}


def load_succulents() -> list[dict[str, str]]:
    with DATA_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def matches_search(succulent: dict[str, str], query: str) -> bool:
    if not query:
        return True

    name = succulent.get('name', '')
    common_name = SCIENTIFIC_TO_COMMON.get(name, name)
    combined_text = f"{name} {common_name} {succulent.get('fact', '')}".lower()
    return query.lower().strip() in combined_text


def resolve_image_source(image_url: str) -> str | None:
    if image_url.startswith(("http://", "https://")):
        return image_url

    local_path = Path(image_url)
    if not local_path.is_absolute():
        local_path = Path(__file__).resolve().parent / image_url

    if not local_path.exists():
        return None

    mime_type, _ = mimetypes.guess_type(local_path.name)
    if not mime_type:
        mime_type = "image/jpeg"

    encoded = base64.b64encode(local_path.read_bytes()).decode("utf-8")
    return f"data:{mime_type};base64,{encoded}"


def extract_scientific_name(succulent: dict[str, str]) -> str | None:
    for key in ("source_page", "image_url"):
        url = succulent.get(key, "").strip()
        if not url or "wiki" not in url:
            continue

        parts = [part for part in url.split("/") if part]
        if not parts:
            continue

        last = parts[-1]
        if last.lower() == "special:filepath" and len(parts) > 1:
            last = parts[-1]

        candidate = last.split("#")[0].split("?")[0]
        if candidate.lower().startswith("special:filepath") and len(parts) > 1:
            candidate = parts[-1]

        if candidate.endswith((".jpg", ".jpeg", ".png", ".gif")):
            candidate = candidate.rsplit(".", 1)[0]

        scientific_name = candidate.replace("_", " ")
        if scientific_name:
            return scientific_name

    return None


def show_succulent_card(succulent: dict[str, str]) -> None:
    raw_name = succulent.get("name", "Unknown succulent")
    scientific_name = succulent.get("scientific_name") or extract_scientific_name(succulent)
    common_name = succulent.get("common_name") or SCIENTIFIC_TO_COMMON.get(raw_name, raw_name)
    display_name = common_name
    fact = html.escape(succulent.get("fact", "No fact yet."))

    if scientific_name:
        normalized_common = common_name.lower().replace(" ", "_")
        normalized_sci = scientific_name.lower().replace(" ", "_")
        if normalized_common != normalized_sci:
            display_name = f"{common_name} ({scientific_name})"

    name = html.escape(display_name)
    image_url = succulent.get("image_url", "").strip()

    if image_url:
        image_src = resolve_image_source(image_url)
        if image_src:
            image_html = f'<img src="{html.escape(image_src)}" alt="{name}" />'
        else:
            image_html = '<div class="card-image-placeholder">Image not found.</div>'
    else:
        image_html = '<div class="card-image-placeholder">No image yet.</div>'

    st.markdown(
        f"""
        <div class="succulent-card">
          <div class="card-title"><h3>{name}</h3></div>
          <div class="card-image">{image_html}</div>
          <div class="card-body"><p>{fact}</p></div>
        </div>
        """,
        unsafe_allow_html=True,
    )


st.set_page_config(page_title="Succulent Explorer", page_icon="🌵", layout="wide")

st.markdown(
    """
    <style>
      .stTextInput input {
        font-size: 18px;
      }
      .succulent-card {
        border: 1px solid #e6e6e6;
        border-radius: 14px;
        padding: 14px;
        min-height: 380px;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.04);
        background: white;
        margin-bottom: 24px;
      }
      .succulent-card .card-title {
        margin-bottom: 10px;
      }
      .succulent-card .card-title h3 {
        margin: 0;
        font-size: 1.1rem;
      }
      .succulent-card .card-image {
        min-height: 180px;
        margin-bottom: 12px;
      }
      .succulent-card .card-image img {
        width: 100%;
        height: 180px;
        object-fit: cover;
        border-radius: 10px;
      }
      .succulent-card .card-image-placeholder {
        width: 100%;
        height: 180px;
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 10px;
        background: #f5f5f5;
        color: #666;
        font-size: 0.95rem;
      }
      .succulent-card .card-body {
        flex-grow: 1;
      }
      .succulent-card .card-body p {
        margin: 0;
        line-height: 1.5;
      }
    </style>
    """,
    unsafe_allow_html=True,
)


st.title("🌵 Succulent Explorer")
st.write("Learn fun facts about succulent plants!")
st.caption("Built with Python + Streamlit")

tabs = st.tabs(["Browse", "Climate Impact"])

with tabs[0]:
    st.markdown(
        """
        <style>
          .stTextInput input {
            font-size: 18px;
          }
        </style>
        """,
        unsafe_allow_html=True,
    )

    search_query = st.text_input(
        "Search succulents by name or fact:",
        placeholder="Try: aloe, fuzzy, striped...",
    )

    all_succulents = load_succulents()
    filtered_succulents = [
        succulent for succulent in all_succulents if matches_search(succulent, search_query)
    ]

    # Initialize session state for pagination
    if "plants_to_show" not in st.session_state:
        st.session_state.plants_to_show = 12  # Show 12 plants initially (4 rows of 3)
    if "scroll_to_new" not in st.session_state:
        st.session_state.scroll_to_new = False

    st.write(f"Showing {min(len(filtered_succulents), st.session_state.plants_to_show)} of {len(filtered_succulents)} plants")

    if not filtered_succulents:
        st.warning("No succulents matched your search. Try another word.")
    else:
        # Display plants in a grid
        plants_to_display = filtered_succulents[:st.session_state.plants_to_show]

        # Render one row of 3 plant cards at a time for straight alignment
        for row_start in range(0, len(plants_to_display), 3):
            row_plants = plants_to_display[row_start : row_start + 3]
            cols = st.columns(3, gap="large")
            for col, succulent in zip(cols, row_plants):
                with col:
                    show_succulent_card(succulent)

        # Load More button
        if st.session_state.plants_to_show < len(filtered_succulents):
            if st.button("Load More Plants", type="primary"):
                st.session_state.plants_to_show += 6  # Load 6 more plants
                st.session_state.scroll_to_new = True
                st.rerun()

            st.markdown(
                """
                <script>
                const loadMoreLabel = "Load More Plants";
                const findLoadMoreButton = () => Array.from(document.querySelectorAll("button")).find(
                  btn => btn.textContent && btn.textContent.trim().includes(loadMoreLabel)
                );
                let loadMorePending = false;
                const clickLoadMore = () => {
                  const btn = findLoadMoreButton();
                  if (!btn || loadMorePending) return;
                  loadMorePending = true;
                  btn.click();
                  setTimeout(() => { loadMorePending = false; }, 1500);
                };
                window.addEventListener("scroll", () => {
                  if (window.innerHeight + window.scrollY >= document.body.offsetHeight - 120) {
                    clickLoadMore();
                  }
                }, { passive: true });
                </script>
                """,
                unsafe_allow_html=True,
            )

        # Auto-scroll down after loading more plants
        if st.session_state.scroll_to_new:
            st.markdown(
                """
                <script>
                window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' });
                </script>
                """,
                unsafe_allow_html=True,
            )
            st.session_state.scroll_to_new = False

with tabs[1]:
    st.header("Climate Impact of Succulents")
    st.write(
        "Succulents play a significant role in combating climate change through their unique adaptations and low environmental footprint. "
        "As drought-tolerant plants, they require minimal water, reducing the energy and resources needed for irrigation. "
        "Many succulents can sequester carbon dioxide, helping to mitigate greenhouse gas emissions."
    )
    st.markdown(
        """
        **Key Contributions:**
        - **Water Conservation:** Succulents use up to 90% less water than traditional lawns, conserving this precious resource in water-scarce regions.
        - **Carbon Sequestration:** Through photosynthesis, succulents absorb CO2 and store it in their tissues, acting as natural carbon sinks.
        - **Green Infrastructure:** Used in green roofs and walls, they provide insulation, reducing energy needs for heating and cooling buildings.
        - **Biodiversity Support:** Planting succulents in arid areas helps prevent desertification and supports local ecosystems.
        - **Low Maintenance:** Their resilience means less need for pesticides and fertilizers, which have high carbon footprints.

        **Examples:**
        - **Agave and Aloe:** These store water efficiently, reducing irrigation needs and supporting reforestation efforts.
        - **Cacti:** In xeriscaping, they replace water-intensive plants, lowering overall water usage by communities.
        - **Sedums:** Commonly used on green roofs, they improve air quality and reduce urban heat islands.

        By choosing succulents, you're contributing to a greener, more sustainable future!
        """
    )

    # Reset button to show initial amount
    if st.session_state.plants_to_show > 12 and search_query == "":
        if st.button("Show Less"):
            st.session_state.plants_to_show = 12
            st.rerun()
