# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://rawkuma.net/"""

from .common import MangaExtractor, ChapterExtractor
from .. import text

BASE_PATTERN = r"(?:https?://)?rawkuma\.(?:net|com)"


class RawkumaBase():
    """Base class for rawkuma extractors"""
    category = "rawkuma"
    root = "https://rawkuma.net"

    def _nuxt_blobs(self, page):
        try:
            data = self._extract_nuxtdata(page).get("data") or {}
        except Exception:
            return ()
        return [
            value["data"]
            for value in data.values()
            if isinstance(value, dict) and "data" in value
        ]

    def _chapter_parts(self, number):
        if isinstance(number, float) and number != int(number):
            chapter, _, minor = str(number).partition(".")
            return text.parse_int(chapter), "." + minor
        if isinstance(number, str):
            chapter, sep, minor = number.partition(".")
            return text.parse_int(chapter), sep + minor
        return text.parse_int(number), ""

    def _chapter_url(self, slug, number):
        if isinstance(number, float) and number == int(number):
            number = int(number)
        return f"{self.root}/series/{slug}/chapter/{number}"


class RawkumaChapterExtractor(RawkumaBase, ChapterExtractor):
    """Extractor for manga chapters from rawkuma.net"""
    archive_fmt = "{chapter_id}_{page}"
    pattern = (BASE_PATTERN + r"(?:"
               r"/series/([^/?#]+)/chapter/(\d+(?:\.\d+)?)"
               r"|/manga/([^/?#]+)/chapter-(\d+(?:\.\d+)?)\.(\d+))")
    example = "https://rawkuma.net/series/TITLE/chapter/123"

    def __init__(self, match):
        slug, chapter, old_slug, old_chapter, _chapter_id = match.groups()
        url = self._chapter_url(slug or old_slug, chapter or old_chapter)
        ChapterExtractor.__init__(self, match, url)

    def metadata(self, page):
        for blob in self._nuxt_blobs(page):
            if isinstance(blob, dict) and "chapter" in blob and "series" in blob:
                chapter = blob["chapter"]
                series = blob["series"]
                major, minor = self._chapter_parts(chapter.get("number"))
                return {
                    "manga"        : series.get("title"),
                    "manga_id"     : text.parse_int(series.get("id")),
                    "chapter"      : major,
                    "chapter_minor": minor,
                    "chapter_id"   : text.parse_int(
                        chapter.get("id") or chapter.get("wpPostId")),
                    "date"         : self.parse_datetime_iso(
                        chapter.get("publishedAt") or chapter.get("createdAt")),
                    "lang"         : "ja",
                    "language"     : "Japanese",
                }

        manga, _, rest = text.extr(page, "<title>", "</title>").partition(
            " Chapter ")
        chapter, _, _ = rest.partition(" |")
        chapter, sep, minor = chapter.partition(".")
        return {
            "manga"        : text.unescape(manga),
            "manga_id"     : 0,
            "chapter"      : text.parse_int(chapter),
            "chapter_minor": sep + minor,
            "chapter_id"   : text.parse_int(self.groups[-1]),
            "lang"         : "ja",
            "language"     : "Japanese",
        }

    def images(self, page):
        for blob in self._nuxt_blobs(page):
            if isinstance(blob, dict) and blob.get("images"):
                images = blob["images"]
                images.sort(key=lambda img: img.get("imageIndex") or 0)
                return [
                    (img["url"], None)
                    for img in images if img.get("url")
                ]

        return [
            (text.extr(img, 'src="', '"'), None)
            for img in text.extract_iter(
                page, '<img class="fitWidth readerPage"', ">")
            if 'src="' in img
        ]


class RawkumaMangaExtractor(RawkumaBase, MangaExtractor):
    """Extractor for manga from rawkuma.net"""
    chapterclass = RawkumaChapterExtractor
    pattern = BASE_PATTERN + r"/(?:series|manga)/([^/?#]+)/?$"
    example = "https://rawkuma.net/series/TITLE"

    def __init__(self, match):
        url = f"{self.root}/series/{match[1]}"
        MangaExtractor.__init__(self, match, url)

    def chapters(self, page):
        series = chapters = None
        for blob in self._nuxt_blobs(page):
            if isinstance(blob, dict) and "slug" in blob and "title" in blob:
                series = blob
            elif (isinstance(blob, list) and blob and
                  isinstance(blob[0], dict) and "number" in blob[0]):
                chapters = blob

        if series is None or not chapters:
            return self._chapters_html(page)

        manga = series["title"]
        manga_id = text.parse_int(series.get("id") or series.get("wpPostId"))
        slug = series.get("slug") or self.groups[0]

        results = []
        for ch in chapters:
            major, minor = self._chapter_parts(ch["number"])
            results.append((self._chapter_url(slug, ch["number"]), {
                "manga"        : manga,
                "manga_id"     : manga_id,
                "chapter"      : major,
                "chapter-minor": minor,
                "chapter_id"   : text.parse_int(ch.get("id")),
            }))
        return results

    def _chapters_html(self, page):
        slug = self.groups[0]
        manga = text.unescape(text.extr(page, "<title>", " |"))
        needle = f"/series/{slug}/chapter/"
        results = []
        seen = set()
        for href in text.extract_iter(page, 'href="', '"'):
            path = href[len(self.root):] if href.startswith(self.root) else href
            if not path.startswith(needle):
                continue
            number = path[len(needle):].split("?", 1)[0].strip("/")
            if not number or number in seen:
                continue
            seen.add(number)
            major, minor = self._chapter_parts(number)
            results.append((self._chapter_url(slug, number), {
                "manga"        : manga,
                "manga_id"     : 0,
                "chapter"      : major,
                "chapter-minor": minor,
                "chapter_id"   : 0,
            }))
        return results
