from bs4 import BeautifulSoup

from scraper import get_author, get_content, get_date, get_title

ARTICLE = """
<h2> Big News </h2>
<span class="contributor-name"><a href="/sara">Sara Ali</a></span>
<span class="post-date"><a href="/day">2 December 2026</a></span>
<div class="entry"><p>First.</p><p>Second.</p></div>
<footer><p>Donate now</p></footer>
"""


def make_soup(html):
    return BeautifulSoup(html, "html.parser")


def test_complete_article():
    soup = make_soup(ARTICLE)
    assert get_title(soup) == "Big News"
    assert get_author(soup) == "Sara Ali"
    assert get_date(soup) == "2 December 2026"
    assert get_content(soup) == "First.\n\nSecond."


def test_empty_page_gives_none():
    soup = make_soup("<p>Nothing here</p>")
    assert get_title(soup) is None
    assert get_author(soup) is None
    assert get_date(soup) is None
    assert get_content(soup) is None


def test_author_without_link_gives_none():
    soup = make_soup('<span class="contributor-name">Sara Ali</span>')
    assert get_author(soup) is None


def test_entry_without_paragraphs_gives_none():
    soup = make_soup('<div class="entry"></div>')
    assert get_content(soup) is None