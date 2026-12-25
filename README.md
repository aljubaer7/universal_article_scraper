# Universal Article-Scraper

A Python-based web scraping pipeline for extracting clean article text from news websites. It crawls category pages, collects article URLs, fetches HTML, extracts article body text using heuristic tag/attribute scoring, and saves validated articles to a text corpus with metadata.

## Aim

This project is intended to create a English text corpus to support NLP/Machine Learning/Deep Learning development.

## Project Structure

```
article_scraper/
├── main.py                     # Entry point: runs the full scraping pipeline
├── collect_urls.py             # URL discovery and filtering (CollectUrls class)
├── fetch_url.py                # HTTP fetching with BeautifulSoup (UrlFetcher class)
├── processor.py                # Core text extraction & validation engine
├── flu_collector.py            # First-level (category) URL collector
├── slu_collector.py            # Second-level (article) URL collector
├── text_collector.py           # Article text collector (main scraping worker)
├── requirements.txt            # Python dependencies
├── run_atricle_scraper.bat     # Windows batch runner
├── data/
│   ├── base_urls.txt           # Seed news-site URLs
│   ├── excludeables.txt        # Domains/paths to exclude (social media, etc.)
│   ├── headers.txt             # HTTP request headers
│   ├── pnoun_prep.txt          # Pronouns & prepositions for sentence scoring
│   ├── metadata.db             # SQLite database for article metadata
│   ├── first_level_urls.txt    # Collected category URLs
│   └── second_level_urls.txt   # Collected article URLs
├── .venv/                      # Virtual environment (gitignored)
├── test/                       # Test notebooks and scripts (gitignored)
├── downloaded_files/           # Downloaded assets (gitignored)
├── __pycache__/                # Python cache (gitignored)
└── .gitignore
```

## Features

- **Multi-stage URL collection** — collects first-level category URLs from base news sites, then second-level article URLs from those categories.
- **Smart URL filtering** — keeps only same-domain internal links, excludes social-media and boilerplate pages.
- **Article text extraction** — scans HTML tags (`div`, `span`, `article`, `section`, `form`, `main`) and attributes to locate the article body automatically.
- **Text validation & cleaning** — filters out navigation/footer noise, joins broken lines, removes concatenated words, and scores sentence quality.
- **Metadata tracking** — saves each article with a unique ID, URL, title, and extracted text lines; optionally writes metadata to SQLite.
- **Delay-controlled collection** — respects a minimum time interval between re-collections.


### Dependencies

- `beautifulsoup4` / `bs4`
- `lxml`
- `requests`
- `pandas`
- `numpy`
- `python-dateutil`, `tzdata`
- `certifi`, `charset-normalizer`, `idna`, `urllib3`, `soupsieve`, `typing-extensions`

## Usage

### Windows (batch runner)

```bash
run_atricle_scraper.bat
```

### Manual

```bash
python main.py
```

`main.py` executes two stages:

    1. **Collect second-level URLs** (`slu_collector.collect_second_level_urls`) — gathers article URLs from category pages.
    2. **Collect article text** (`text_collector.collect_article_text`) — visits each article URL, extracts the article body, and appends it to the output corpus file.


## How It Works

### Stage 1 — First-level URL collection (`flu_collector.py`)
Reads seed URLs from `data\base_urls.txt`, fetches each homepage, and extracts first-level category URLs (e.g., `/technology`, `/business`). Results are saved to `data\first_level_urls.txt`.

### Stage 2 — Second-level URL collection (`slu_collector.py`)
Reads category URLs from `data\first_level_urls.txt`, fetches each category page, and collects second-level article URLs. Collection only runs if the last run was `min_delay` hours ago (default 36 hours). Results are saved to `data\second_level_urls.txt`.

### Stage 3 — Article text extraction (`text_collector.py` + `processor.py`)
For each second-level URL:

    1. Fetches the page and strips unwanted tags (`script`, `style`, `footer`, `img`, etc.).
    2. Extracts the page title.
    3. Searches HTML tag/attribute combinations to find the article body (`SearchByAttributes`).
    4. Validates the extracted text (`TextValidator`): line count, total length, average line length, punctuation density, unique subjects, etc.
    5. Scores sentences for quality (capitalization, end punctuation, word count, pronoun/preposition usage).
    6. If valid, saves the article with a unique ID, URL, title, and text lines to the corpus text file (and optionally to SQLite).

## Configuration

### Text validation defaults (`processor.py`)

| Parameter | Default | Description |
|---|---|---|
| `min_text_lines` | 4 | Minimum number of text lines |
| `avg_line_len` | 80 | Minimum average characters per line |
| `min_text_length` | 1000 | Minimum total text length |
| `max_line_len_p` | 50 | Max % of text in the longest line |
| `max_tdot` | 5 | Max ellipsis count |
| `max_colon` | 15 | Max colon count |
| `min_sent_score` | 0.50 | Minimum sentence quality score |

`text_collector.py` uses its own tuned parameter set when calling the processor.

### Collector settings

- `slu_collector.collect_second_level_urls(min_delay=36)` — hours between re-collections.
- `collect_urls.CollectUrls.get_slurl(..., max_url=25)` — max article URLs per category.

## Limitations

- Web-scraping solely relies on python **requests** library. Websites with scraping protection enabled can't be scraped.
- Text searching method uses soup.find() to get text article. If an article is divided into multiple tag-attribute across the html, get_textLines() method will take only first part of the article and the rest will be ignored. Though it is less common situation.

## Notes

- The `.gitignore` excludes `test/`, `__pycache__/`, `downloaded_files/`, `saved_soups/`, `.ipynb_checkpoints`, `test.ipynb`, and `latest_logs/`.
- A virtual environment (`.venv`) is expected; activate it before running scripts.

## License

This project is provided as-is for personal/article-corpus building use.