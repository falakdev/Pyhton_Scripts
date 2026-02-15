"""
Web Scraper - A simple web scraping automation script
Scrapes title and links from a webpage
"""

import requests
from bs4 import BeautifulSoup
import json
from urllib.parse import urljoin, urlparse
import urllib3

# Disable SSL warnings for testing (not recommended for production)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def scrape_website(url, output_file='scraped_data.json'):
    """
    Scrape a website and extract title, links, and basic information
    
    Args:
        url (str): The URL to scrape
        output_file (str): Output JSON file name
    """
    try:
        print(f"Scraping: {url}")
        
        # Send GET request
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        # Note: verify=False is for testing only. In production, use proper SSL certificates
        response = requests.get(url, headers=headers, timeout=10, verify=False)
        response.raise_for_status()
        
        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract data
        data = {
            'url': url,
            'title': soup.title.string if soup.title else 'No title',
            'links': [],
            'paragraphs': []
        }
        
        # Extract all links
        for link in soup.find_all('a', href=True):
            href = link['href']
            absolute_url = urljoin(url, href)
            data['links'].append({
                'text': link.get_text(strip=True),
                'url': absolute_url
            })
        
        # Extract first few paragraphs
        paragraphs = soup.find_all('p')
        for p in paragraphs[:5]:  # Limit to first 5 paragraphs
            text = p.get_text(strip=True)
            if text:
                data['paragraphs'].append(text)
        
        # Save to JSON
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        print(f"[OK] Scraping completed! Data saved to {output_file}")
        print(f"  - Found {len(data['links'])} links")
        print(f"  - Found {len(data['paragraphs'])} paragraphs")
        
        return data
        
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Error fetching URL: {e}")
        return None
    except Exception as e:
        print(f"[ERROR] Error: {e}")
        return None


def main():
    """Main function to run the scraper"""
    # Example: Scrape a simple website
    # You can change this to any URL you want to scrape
    test_url = "https://example.com"
    
    print("=" * 50)
    print("Web Scraper - Python Automation Script")
    print("=" * 50)
    
    # Scrape the website
    result = scrape_website(test_url)
    
    if result:
        print("\nSample of scraped data:")
        print(f"Title: {result['title']}")
        if result['links']:
            print(f"\nFirst 3 links:")
            for link in result['links'][:3]:
                print(f"  - {link['text'][:50]}: {link['url']}")


if __name__ == "__main__":
    main()

