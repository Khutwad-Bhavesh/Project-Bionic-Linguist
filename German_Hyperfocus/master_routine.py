from bayern_scraper import fetch_kicker_news, save_daily_study_sheet
import re

def extract_german_vocab(text):
    # In German, all nouns are capitalized. This regex grabs capitalized words > 3 letters.
    # We also grab any word longer than 7 letters to catch long verbs/adjectives.
    words = re.findall(r'\b[A-ZÄÖÜ][a-zäöüß]{3,}\b|\b[a-zäöüß]{7,}\b', text)
    unique_words = list(set(words))
    
    # Create a dictionary: German -> English Placeholder
    # We cap it at 10 words so we don't overwhelm the daily Anki session
    vocab_dict = {word: "Translation pending..." for word in unique_words[:10]}
    return vocab_dict

def run_daily_routine():
    print("=== INITIALIZING HYPERFOCUS ROUTINE ===")
    
    # Step 1: Scrape the news
    print("\n[Step 1] Scraping data...")
    article_text = fetch_kicker_news()
    
    if not article_text:
        print("Failed to scrape data. Aborting routine.")
        return
        
    save_daily_study_sheet(article_text)
    print("[Step 1] Complete! Markdown file generated.")
    
    # Step 2: Extract Vocabulary
    print("\n[Step 2] Extracting high-value vocabulary...")
    vocab_dict = extract_german_vocab(article_text)
    print(f"Extracted {len(vocab_dict)} words for today's study session:")
    for word in vocab_dict.keys():
        print(f" - {word}")
        
    print("\n[Step 2] Complete!")
    
if __name__ == "__main__":
    run_daily_routine()
