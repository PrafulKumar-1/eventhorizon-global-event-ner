import spacy
import requests
from bs4 import BeautifulSoup

# Load a pre-trained spaCy model (you might need to download one)
# python -m spacy download en_core_web_sm
nlp = spacy.load("en_core_web_sm")

def extract_event_info(text):
    """
    Extracts event information (location, organization, participants) from text using NER.
    """
    doc = nlp(text)
    event_info = {
        "locations": [],
        "organizations": [],
        "persons": [],
        "dates": []
    }

    for ent in doc.ents:
        if ent.label_ == "GPE":
            event_info["locations"].append(ent.text)
        elif ent.label_ == "ORG":
            event_info["organizations"].append(ent.text)
        elif ent.label_ == "PERSON":
            event_info["persons"].append(ent.text)
        elif ent.label_ == "DATE":
            event_info["dates"].append(ent.text)

    return event_info

def scrape_article(url):
    """
    Scrapes the text content from a news article URL.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()  # Raise HTTPError for bad responses (4xx or 5xx)
        soup = BeautifulSoup(response.content, "html.parser")
        # Extract text from <p> tags (adjust as needed for different websites)
        paragraphs = soup.find_all("p")
        text = "\n".join([p.text for p in paragraphs])
        return text
    except requests.exceptions.RequestException as e:
        print(f"Error scraping {url}: {e}")
        return None

def main():
    """
    Main function to demonstrate event information extraction.
    """
    # Sample news article text (replace with actual scraped content)
    sample_text = """
    The World Economic Forum will hold its annual meeting in Davos, Switzerland from January 15-19, 2024.
    Key participants include Ursula von der Leyen, president of the European Commission, and Ajay Banga, president of the World Bank.
    The event will focus on global cooperation and addressing climate change.
    """

    # Alternatively, scrape from a URL:
    # article_url = "https://www.example.com/news/article" # Replace with a real URL
    # sample_text = scrape_article(article_url)

    if sample_text:
        event_data = extract_event_info(sample_text)
        print("Event Information:")
        print("Locations:", event_data["locations"])
        print("Organizations:", event_data["organizations"])
        print("Participants:", event_data["persons"])
        print("Dates:", event_data["dates"])
    else:
        print("No text to process.")

if __name__ == "__main__":
    main()