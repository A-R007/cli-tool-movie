# Movie CLI Tool

A command-line interface tool for browsing and downloading movies from TBCPL-linked torrent sites.

## Features

- 🎬 Browse movies from multiple torrent sites
- 🔍 Search for movies by title
- 📥 Download torrents via magnet links or .torrent files
- 🎨 Beautiful CLI interface with Rich library

## Requirements

- Python 3.7+
- A torrent client installed (qBittorrent, Transmission, Deluge, etc.)

## Installation

1. Clone this repository:
```bash
git clone <your-repo-url>
cd cli-tool-movie
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Make sure you have a torrent client installed:
```bash
# On Ubuntu/Debian
sudo apt install qbittorrent
# or
sudo apt install transmission

# On macOS
brew install --cask qbittorrent
# or
brew install --cask transmission

# On Arch Linux
sudo pacman -S qbittorrent
# or
sudo pacman -S transmission-gtk
```

## Usage

Run the CLI tool (both commands work):
```bash
# Using the browse subcommand
python movie_cli.py browse

# Or simply run without arguments (browse is the default)
python movie_cli.py
```

The tool will:
1. Fetch available torrent sites from TBCPL
2. Let you select a site
3. Search for movies on that site
4. Open the torrent/magnet link in your default torrent client

## Project Structure

```
cli-tool-movie/
├── movie_cli.py              # Main CLI application
├── scrapers/
│   ├── tbcpl_scraper.py     # TBCPL site scraper
│   └── site_scraper_template.py  # Template for site-specific scrapers
├── utils/
│   └── helpers.py           # Helper functions
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Customization

To add support for specific torrent sites, create a new scraper class based on `site_scraper_template.py` and modify the HTML parsing logic according to the site's structure. The scraper should extract magnet links or .torrent file URLs.

## How It Works

1. The tool scrapes TBCPL.lol to get a list of linked torrent sites
2. When you select a site and search, it looks for:
   - **Magnet links** (preferred) - starts with `magnet:`
   - **.torrent files** - URLs ending in `.torrent`
3. The found link is opened with your system's default torrent client using `xdg-open` (Linux), `open` (macOS), or `start` (Windows)

## Disclaimer

This tool is for educational purposes only. Please respect copyright laws and only download content you have the legal right to access. The authors are not responsible for any misuse of this tool.
