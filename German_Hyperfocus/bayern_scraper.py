import requests
from bs4 import BeautifulSoup
from bionic_converter import bionic_read
import datetime

def fetch_kicker_news():
    print("Fetching latest Bundesliga news from Kicker.de RSS feed...")
    # The official FC Bayern site has extremely strict bot protection (403 Forbidden).
    # Instead, we use Kicker.de's public RSS feed, which is reliable and natively German.
    url = "https://newsfeed.kicker.de/news/bundesliga"
    headers = {"User-Agent": "Mozilla/5.0"}
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch RSS feed: {e}")
        return None
        
    # Parse the XML RSS feed using the built-in html parser to avoid extra dependencies
    soup = BeautifulSoup(response.content, 'html.parser')
    items = soup.find_all('item')
    
    # Try to find a Bayern Munich article first
    target_item = None
    for item in items:
        title = item.title.text if item.title else ""
        if "Bayern" in title or "München" in title or "FCB" in title:
            target_item = item
            break
            
    # Fallback to the latest top Bundesliga article if no Bayern specific news today
    if not target_item and items:
        target_item = items[0]
        
    if not target_item:
        print("No articles found in the feed.")
        return None
        
    title = target_item.title.text
    description = target_item.description.text
    link = target_item.link.text
    
    print(f"Found article: {title}")
    
    # Format the text we want to study
    article_text = f"Titel: {title}\n\n"
    article_text += f"Zusammenfassung: {description}\n\n"
    article_text += f"Quelle: {link}"
    
    return article_text

def save_daily_study_sheet(text):
    if not text:
        print("No text to process.")
        return
        
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    filename = f"Bayern_Daily_News_{date_str}.md"
    
    print("Applying Bionic Reading algorithm...")
    
    # Apply bionic reading line by line to preserve formatting
    lines = text.split("\n")
    bionic_lines = []
    for line in lines:
        if line.startswith("Quelle:"):
            bionic_lines.append(line) # Don't format the URL
        elif line.strip():
            bionic_lines.append(bionic_read(line))
        else:
            bionic_lines.append("")
            
    bionic_text = "\n".join(bionic_lines)
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"# Daily German Study Sheet - {date_str}\n\n")
        f.write("> **Routine Trigger**: Read this Kicker.de article summary.\n\n")
        f.write(bionic_text)
        
    print(f"Success! 🚀 Saved your study material to: {filename}")

if __name__ == "__main__":
    text = fetch_kicker_news()
    if text:
        save_daily_study_sheet(text)
