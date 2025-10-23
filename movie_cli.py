import typer
from rich.console import Console
from scrapers.tbcpl_scraper import TBCPLScraper
from utils.helpers import select_from_list

app = typer.Typer()
console = Console()

tbcpl = TBCPLScraper()

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """Movie CLI Tool - Browse and download movies from TBCPL linked torrent sites."""
    if ctx.invoked_subcommand is None:
        # If no subcommand is provided, run browse by default
        browse()

@app.command()
def browse():
    """Browse and download movies from TBCPL linked torrent sites."""
    console.print("[bold green]Fetching linked torrent sites from TBCPL...[/bold green]")
    sites = tbcpl.get_sites()
    if not sites:
        console.print("[red]No sites found![/red]")
        raise typer.Exit()

    selected_site = select_from_list("Choose a torrent site:", sites)
    scraper = tbcpl.create_scraper_for_site(selected_site["url"])

    query = input(f"Enter search query for {selected_site['name']}: ")
    results = scraper.search(query)

    if not results:
        console.print("[red]No results found![/red]")
        raise typer.Exit()

    selected_movie = select_from_list("Choose a movie to download:", [{"name": r["title"], "url": r["link"]} for r in results])
    scraper.open_torrent(selected_movie["url"])

if __name__ == "__main__":
    app()
