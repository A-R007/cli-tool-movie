import requests
from bs4 import BeautifulSoup
from rich.console import Console
import re

console = Console()

class SiteScraper:
    """
    Template for scraping torrent/download sites linked from TBCPL.
    Searches for movies and extracts torrent/magnet links.
    """

    def __init__(self, base_url: str):
        self.base_url = base_url

    def search(self, query: str):
        """
        Search for movies/shows on this site.
        Returns a list of results with title and torrent/magnet link.
        """
        search_url = f"{self.base_url}/search?q={query.replace(' ', '+')}"
        try:
            response = requests.get(search_url, timeout=10)
            response.raise_for_status()
        except Exception as e:
            console.print(f"[red]Failed to fetch search results: {e}[/red]")
            return []

        soup = BeautifulSoup(response.text, "lxml")
        results = []

        # Look for torrent/magnet links
        # Check for magnet links first
        for a in soup.find_all("a", href=True):
            href = a["href"]
            if href.startswith("magnet:"):
                title = a.text.strip() or a.get("title", "Unknown")
                results.append({"title": title, "link": href, "type": "magnet"})
        
        # If no magnet links, look for .torrent files
        if not results:
            for a in soup.find_all("a", href=True):
                href = a["href"]
                if ".torrent" in href.lower():
                    title = a.text.strip() or a.get("title", "Unknown")
                    if not href.startswith("http"):
                        href = self.base_url + href
                    results.append({"title": title, "link": href, "type": "torrent"})

        return results

    def open_torrent(self, torrent_link: str):
        """
        Open a torrent/magnet link in the default torrent client.
        """
        import subprocess
        import platform
        
        console.print(f"[green]Opening torrent link...[/green]")
        
        system = platform.system()
        try:
            if system == "Linux":
                # Try common torrent clients on Linux
                subprocess.run(["xdg-open", torrent_link])
            elif system == "Darwin":  # macOS
                subprocess.run(["open", torrent_link])
            elif system == "Windows":
                subprocess.run(["start", torrent_link], shell=True)
            else:
                console.print(f"[yellow]Please open this link manually:[/yellow]\n{torrent_link}")
        except Exception as e:
            console.print(f"[red]Failed to open torrent client: {e}[/red]")
            console.print(f"[yellow]Copy this link manually:[/yellow]\n{torrent_link}")
