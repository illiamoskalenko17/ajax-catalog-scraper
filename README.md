# AJAX Catalog Scraper

A lightweight Python scraper for collecting product listings from e-commerce catalogs that load items via AJAX JSON endpoints (`productTiles`).

## Features
- **AJAX JSON Parsing:** Extracts HTML product cards directly from JSON responses without browser automation.
- **Smart Pagination:** Automatically iterates through catalog pages and stops when no new items are found.
- **Deduplication:** Tracks visited product URLs via a `set` to prevent duplicate entries.
- **Status Filtering:** Collects only available items (`В наличии`, `Заканчивается`) and saves their status.
- **JSON Export:** Saves structured results (`Name`, `Price`, `URL`, `Status`) to `Parsed_Data.json` with UTF-8 encoding.

## Tech Stack
- Python 3.10+
- `requests`
- `beautifulsoup4`
- `lxml`

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/your-repo-name.git
   cd your-repo-name