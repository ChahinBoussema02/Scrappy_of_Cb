# News Scraper

A command-line tool that takes a Global Voices article URL and prints
the title, author, date and clean text.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

## Usage

```bash
python3 scraper.py "ARTICLE_URL"
```

## Tests

```bash
python3 -m pytest
```

The tests use small HTML samples, so they need no internet connection.

## Design decisions

- Downloading and parsing are separate, so parsing can be tested offline.
- A missing author or date is shown as "Unknown". A missing title or text
  stops the program, because there is no article to show.
- The scraper identifies itself and uses a timeout. Wait 10 seconds between
  runs, as the site's robots.txt asks.

## Limitations

- It only works with Global Voices, and a redesign could break it.
- It returns only the first listed author.
- Photo captions are included in the text.

## About

A learning project, typed by hand with an AI tutor for guidance and review.
Global Voices content is licensed under Creative Commons Attribution.