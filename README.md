# Book tracker

Book tracker summarizes prices and ratings from three categories of the demo bookshop Books to Scrape. A shop owner can use the report to benchmark their own prices against the stored catalogue.

## Run the report and tests

Install [uv](https://docs.astral.sh/uv/getting-started/installation/), then run these commands from the repository root. uv uses Python 3.14 and installs the locked dependencies. The checked-in `books.json` makes the report and tests independent of Firecrawl and Claude Code.

```sh
uv run python report.py
uv run pytest
```

If `books.json` is missing, restore the tracked copy or collect a fresh copy using the steps below.

## Refresh the catalogue

1. Install Node.js and Claude Code. Set `FIRECRAWL_API_KEY` privately in your shell, then register the MCP server from the repository root. On Windows, use `npx.cmd` in place of `npx` if PowerShell blocks the script shim.

   ```sh
   claude mcp add --scope local firecrawl -- npx -y firecrawl-mcp@3
   claude
   ```

2. In that Claude Code session, use `/mcp` to check the connection. Ask Claude to map `https://books.toscrape.com` with Firecrawl and identify the category URLs before any scrape. Review the tool call before approving it.
3. Use Firecrawl Scrape with raw HTML on [Travel](https://books.toscrape.com/catalogue/category/books/travel_2/index.html), [Mystery page 1](https://books.toscrape.com/catalogue/category/books/mystery_3/index.html), [Mystery page 2](https://books.toscrape.com/catalogue/category/books/mystery_3/page-2.html) and [Science](https://books.toscrape.com/catalogue/category/books/science_22/index.html). Check the pagination on each category for changes.
4. For each book card, take the full `title` from the link's `title` attribute, the `category` from the page heading, the numeric `price` in pounds from the price label, the integer `rating` from the `star-rating` CSS class, and the Boolean `in_stock` from the availability text. Save one JSON array with exactly those five keys per book.
5. Compare the category totals and sample entries with the category pages in a browser before replacing `books.json`. Then rerun the report and tests.

## Data checks

The four category pages were opened in a browser. The displayed totals were 11 Travel, 32 Mystery and 14 Science. Mystery showed 20 entries on page 1 and 12 on page 2. All 57 records matched the browser values for title, category, price, rating and stock status. Three checked entries per category are listed below.

| Category | Full title | Price | Rating | In stock |
| --- | --- | ---: | ---: | --- |
| Travel | It's Only the Himalayas | £45.17 | 2 | Yes |
| Travel | Full Moon over Noah’s Ark: An Odyssey to Mount Ararat and Beyond | £49.43 | 4 | Yes |
| Travel | See America: A Celebration of Our National Parks & Treasured Sites | £48.87 | 3 | Yes |
| Mystery | Sharp Objects | £47.82 | 4 | Yes |
| Mystery | In a Dark, Dark Wood | £19.63 | 1 | Yes |
| Mystery | The Mysterious Affair at Styles (Hercule Poirot #1) | £24.80 | 4 | Yes |
| Science | The Most Perfect Thing: Inside (and Outside) a Bird's Egg | £42.96 | 4 | Yes |
| Science | Immunity: How Elie Metchnikoff Changed the Course of Modern Medicine | £57.36 | 5 | Yes |
| Science | The Origin of Species | £10.01 | 4 | Yes |

During collection, the full title attributes supplied text shortened on the visible cards, HTML entities such as `&amp;` were decoded, and Mystery's second page supplied the final 12 entries. The browser comparison found no remaining discrepancies.
