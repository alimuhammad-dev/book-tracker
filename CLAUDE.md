# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server and reports on prices.

## Common commands

- Run the report with `uv run python report.py`.
- Run the tests with `uv run pytest`.

## Rules

- Only scrape books.toscrape.com.
- Map before scraping. Ask the user before crawling the whole site.
- Store prices as JSON numbers in pounds.
- Never print, log or save the Firecrawl API key in this repository.
