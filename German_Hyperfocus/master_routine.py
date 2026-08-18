from bayern_scraper import fetch_kicker_news, save_daily_study_sheet

def run_daily_routine():
    print("=== INITIALIZING HYPERFOCUS ROUTINE ===")
    
    # Step 1: Scrape the news
    print("\n[Step 1] Scraping data...")
    article_text = fetch_kicker_news()
    
    if not article_text:
        print("Failed to scrape data. Aborting routine.")
        return
        
    # Save the daily reading sheet
    save_daily_study_sheet(article_text)
    print("\n[Step 1] Complete! Markdown file generated.")
    
if __name__ == "__main__":
    run_daily_routine()
