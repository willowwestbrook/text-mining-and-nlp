import os
import time
import requests
from bs4 import BeautifulSoup
from tqdm import tqdm
from urllib.parse import urljoin
import zipfile

pip install beautifulsoup4 requests tqdm



# === SETTINGS ===
SAVE_DIR = "apple_pie_recipes"
ZIP_FILE = "apple_pie_recipes.zip"
MAX_RECIPES = 200
SEARCH_URL = "https://www.allrecipes.com/search?q=apple+pie&page={}"
HEADERS = {"User-Agent": "Mozilla/5.0"}

# === CREATE SAVE FOLDER ===
os.makedirs(SAVE_DIR, exist_ok=True)

# === GET RECIPE LINKS FROM SEARCH RESULTS ===
def get_recipe_links(max_pages=50):
    print("🔍 Gathering recipe URLs...")
    links = set()
    for page in range(1, max_pages + 1):
        url = SEARCH_URL.format(page)
        res = requests.get(url, headers=HEADERS)
        soup = BeautifulSoup(res.text, "html.parser")
        anchors = soup.select("a.card__titleLink, a.card__title-link")
        for a in anchors:
            link = a.get("href")
            if link and "apple" in link.lower() and "pie" in link.lower():
                links.add(link)
        if len(links) >= MAX_RECIPES:
            break
        time.sleep(1)  # Be polite
    return list(links)[:MAX_RECIPES]

# === SCRAPE SINGLE RECIPE PAGE ===
def scrape_recipe(url):
    try:
        res = requests.get(url, headers=HEADERS, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        title = soup.find("h1").get_text(strip=True)

        ingredients = [i.get_text(strip=True) for i in soup.select("span.ingredients-item-name")]
        steps = [s.get_text(strip=True) for s in soup.select("li.subcontainer.instructions-section-item > div.section-body")]

        if not ingredients or not steps:
            return None, None

        content = f"{title}\n\nIngredients:\n" + "\n".join(ingredients) + "\n\nInstructions:\n" + "\n".join(steps)
        return title, content
    except:
        return None, None

# === SAVE RECIPE TO TXT FILE ===
def save_recipe(content, index):
    filename = f"Recipe_{index:03d}.txt"
    path = os.path.join(SAVE_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# === ZIP THE FOLDER ===
def zip_folder():
    with zipfile.ZipFile(ZIP_FILE, "w") as zf:
        for filename in os.listdir(SAVE_DIR):
            filepath = os.path.join(SAVE_DIR, filename)
            zf.write(filepath, arcname=filename)

# === MAIN RUN ===
def main():
    links = get_recipe_links()
    print(f"📝 Found {len(links)} recipe URLs. Scraping...")

    count = 0
    for i, url in enumerate(tqdm(links)):
        title, content = scrape_recipe(url)
        if content:
            save_recipe(content, count + 1)
            count += 1
        if count >= MAX_RECIPES:
            break

    print(f"\n✅ Saved {count} recipes.")
    print("📦 Creating zip file...")
    zip_folder()
    print(f"🎉 Done! Recipes saved in '{SAVE_DIR}/' and zipped as '{ZIP_FILE}'")

if __name__ == "__main__":
    main()
