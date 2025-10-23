import requests
from bs4 import BeautifulSoup
from rich.console import Console
from .site_scraper_template import SiteScraper

console = Console()

class TBCPLScraper:
    """
    Scrapes TBCPL.lol to get all linked torrent/download sites.
    """
    TBCPL_URL = "https://tbcpl.lol/"

    def get_sites(self):
        try:
            response = requests.get(self.TBCPL_URL, timeout=10)
            response.raise_for_status()
        except Exception as e:
            console.print(f"[red]Failed to fetch TBCPL: {e}[/red]")
            return []

        soup = BeautifulSoup(response.text, "lxml")
        sites = []

        # Scrape all links that look like torrent/download sites
        for a in soup.find_all("a", href=True):
            href = a["href"]
            text = a.text.strip()
            # Filter for external links with meaningful text
            if href.startswith("http") and text and len(text) > 2:
                # Avoid duplicate entries
                if not any(site["url"] == href for site in sites):
                    sites.append({"name": text, "url": href})

        return sites

    def create_scraper_for_site(self, site_url: str):
        return SiteScraper(site_url)
