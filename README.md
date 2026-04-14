# Artist Web Scraper

A small Python project that scrapes an artist's Wikipedia page and identifies nations mentioned by country name or demonym.

## What it does

- Takes an artist name as input.
- Loads Wikipedia article text for that artist.
- Searches the article for country names and demonyms (like "French", "American", etc.).
- Outputs the nations mentioned, in the order they are found.

## How it works today

- `scraper.py` is the main script.
- `nationinfo.py` loads nation and demonym data from `data/demonym.csv` and develops mappings passed to `scraper.py`.
- `scraper.py` Then counts mentions using the mappings from `nationinfo.py` on the Wikipedia page.

## Current scope

This project is intentionally simple for now:

- It only scrapes one Wikipedia page per artist.
- It only reports nations that appear in the page text.
- It does not yet do advanced ranking, filtering, or multiple-page analysis.

## Notes

The project is a basic prototype, and it can be expanded later to support more robust scraping, better mention ordering, and richer artist data analysis.
