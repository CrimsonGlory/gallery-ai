# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://asurascans.com/"""

from .common import ChapterExtractor, MangaExtractor
from .. import text, util

BASE_PATTERN = r"(?:https?://)?(?:www\.)?asurascans\.com"


class AsurascansBase():
    """Base class for asurascans extractors"""
    category = "asurascans"
    root = "https://asurascans.com"
    cookies_domain = ".asurascans.com"
    browser = "firefox"

    def _extract_islands(self, page):
        for match in text.re(r'<astro-island[^>]*props="([^"]+)"').finditer(page):
            try:
                raw = util.json_loads(text.unescape(match[1]))
            except ValueError:
                continue
            if isinstance(raw, dict):
                yield {k: _unastro(v) for k, v in raw.items()}

    @staticmethod
    def _parse_chapter_number(number):
        if number is None:
            return 0, ""
        chapter, sep, minor = str(number).partition(".")
        if minor == "0":
            sep = minor = ""
        return text.parse_int(chapter), sep + minor


class AsurascansChapterExtractor(AsurascansBase, ChapterExtractor):
    """Extractor for manga chapters from asurascans.com"""
    pattern = BASE_PATTERN + r"(/comics/[^/?#]+/chapters?/[^/?#]+)"
    example = "https://asurascans.com/comics/TITLE/chapter/1"

    def _find_chapter_props(self, page):
        for props in self._extract_islands(page):
            if "pages" in props:
                return props
        return None

    def metadata(self, page):
        props = self._find_chapter_props(page)

        if not props:
            raise self.exc.AbortExtraction("Unable to find chapter data")
        self._props = props

        chapter, minor = self._parse_chapter_number(
            props.get("chapterNumber"))

        if props.get("isLocked") and not props.get("pages"):
            self.log.warning(
                "Chapter %s%s is locked (premium/login required)",
                chapter, minor)

        return {
            "manga"        : props.get("seriesName") or "",
            "manga_id"     : props.get("seriesId"),
            "chapter_id"   : props.get("chapterId"),
            "chapter"      : chapter,
            "chapter_minor": minor,
            "title"        : props.get("chapterTitle") or "",
            "date"         : self.parse_datetime_iso(
                props.get("chapterPublishedAt")),
            "is_locked"    : bool(props.get("isLocked")),
            "is_premium"   : bool(props.get("isPremium")),
            "lang"         : "en",
            "language"     : "English",
        }

    def images(self, page):
        props = getattr(self, "_props", None) or self._find_chapter_props(page)
        if not props:
            return ()

        results = []
        for p in props.get("pages") or ():
            if not p or not (url := p.get("url")):
                continue

            results.append((url, None))
        return results


class AsurascansMangaExtractor(AsurascansBase, MangaExtractor):
    """Extractor for manga from asurascans.com"""
    chapterclass = AsurascansChapterExtractor
    pattern = BASE_PATTERN + r"(/comics/[^/?#]+)/?$"
    example = "https://asurascans.com/comics/TITLE"

    def chapters(self, page):
        series_meta = {}
        raw_chapters = None

        for props in self._extract_islands(page):
            if "title" in props and "genres" in props:
                series_meta = {
                    "manga"   : props.get("title") or "",
                    "manga_id": props.get("seriesId"),
                    "author"  : props.get("author") or "",
                    "artist"  : props.get("artist") or "",
                    "status"  : props.get("status") or "",
                    "type"    : props.get("type") or "",
                    "genres"  : [
                        g["name"] for g in props.get("genres") or ()
                        if isinstance(g, dict) and "name" in g
                    ],
                    "lang"    : "en",
                    "language": "English",
                }
            elif "chapters" in props:
                raw_chapters = props.get("chapters") or ()

        if raw_chapters is None:
            raise self.exc.AbortExtraction("Unable to find chapters")

        results = []
        base = self.page_url
        for ch in raw_chapters:
            if not isinstance(ch, dict):
                continue
            num = ch.get("number")
            if num is None:
                continue

            chapter, minor = self._parse_chapter_number(num)
            data = series_meta.copy()
            data["chapter"] = chapter
            data["chapter_minor"] = minor
            data["title"] = ch.get("title") or ""
            data["is_premium"] = bool(ch.get("is_premium"))
            data["chapter_id"] = ch.get("id") or 0
            if published := ch.get("published_at"):
                data["date"] = self.parse_datetime_iso(published)

            results.append((f"{base}/chapter/{num}", data))

        return results


def _unastro(val):
    if isinstance(val, list):
        if len(val) == 1 and val[0] == 0:
            return None
        if len(val) == 2 and val[0] == 0:
            inner = val[1]
            if isinstance(inner, dict):
                return {k: _unastro(v) for k, v in inner.items()}
            return inner
        if len(val) == 2 and val[0] == 1:
            return [_unastro(item) for item in val[1]]
    if isinstance(val, dict):
        return {k: _unastro(v) for k, v in val.items()}
    return val
