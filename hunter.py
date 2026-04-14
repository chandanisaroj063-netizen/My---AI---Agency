import requests
from bs4 import BeautifulSoup

def hunt_news():
    print("--- Member 1: The Hunter is Scanning for Trends ---")
    # Google News India (Tech) ka link
    url = "https://news.google.com/topics/CAAqJggKIiBDQkFTRWdvSUwyMHZNRGRqTVhZU0ZtdHZZMndvQUFQAQ?hl=en-IN&gl=IN&ceid=IN%3Aen"
    headers = {'User-Agent': 'Mozilla/5.0'}
    
    try:
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Headlines dhoondhne ka logic
        headlines = soup.find_all('a', class_='gPFEn')
        
        print("\nTop Trending Headlines Found:")
        for i, item in enumerate(headlines[:3]):
            print(f"{i+1}. {item.text}")
            
    except Exception as e:
        print(f"Error while hunting: {e}")

if __name__ == "__main__":
    hunt_news()
