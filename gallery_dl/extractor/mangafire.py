# -*- coding: utf-8 -*-

# Copyright 2025-2026 Mike Fährmann
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://mangafire.to/"""

from .common import ChapterExtractor, MangaExtractor
from .. import text, util

BASE_PATTERN = r"(?:https?://)?(?:www\.)?mangafire\.to"


class MangafireBase():
    """Base class for mangafire extractors"""
    category = "mangafire"
    root = "https://mangafire.to"

    def _manga_info(self, manga_id):
        manga = self.request_api("/titles/" + manga_id)["data"]
        poster = manga.pop("poster", None) or {}
        hid = manga.get("hid") or manga.get("id")

        manga["manga"] = manga.pop("title")
        manga["manga_id"] = hid
        manga["manga_hid"] = hid
        manga["manga_slug"] = manga.pop("slug")
        manga["manga_titles"] = manga.pop(
            "alt_titles", manga.pop("altTitles", ()))
        manga["cover"] = poster.get("large") or poster.get("medium")
        syn = manga.pop("synopsis_html", None)
        if syn is None:
            syn = manga.pop("synopsisHtml", "")
        manga["description"] = text.unescape(text.remove_html(syn))
        manga["author"] = self._names(manga.pop("authors", ()))
        manga["artist"] = self._names(manga.pop("artists", ()))
        manga["themes"] = self._names(manga.pop("themes", ()))
        manga["tags"] = self._names(manga.pop("genres", ()))
        manga["demographic"] = self._names(manga.pop("demographics", ()))
        manga["year"] = text.parse_int(manga.get("year"))
        rating = manga.get("rating")
        if isinstance(rating, dict):
            manga["rating"] = text.parse_float(rating.get("average"))
        return manga

    def _names(self, items):
        names = []
        for item in items or ():
            names.append(item.get("name") or item.get("title"))
        return names

    def _chapter_info(self, info):
        chapter_info = str(info["number"])
        for prefix in ("chapter-", "chapter ", "vol-", "volume-"):
            if chapter_info.lower().startswith(prefix):
                chapter_info = chapter_info[len(prefix):]
                break
        kind = info.get("type") or ""

        if kind == "volume":
            return {
                "volume"        : text.parse_int(info["number"]),
                "volume_id"     : info.get("id", 0),
                "chapter"       : 0,
                "chapter_minor" : "",
                "chapter_string": chapter_info,
                "chapter_id"    : info.get("id", 0),
                "chapter_type"  : kind,
                "official"      : False,
                "title"         : info.get("name") or "",
                "lang"          : info.get("language"),
            }

        chapter, sep, minor = chapter_info.partition(".")
        created = info.get("created_at", info.get("createdAt"))
        return {
            "chapter"       : text.parse_int(chapter),
            "chapter_minor" : sep + minor,
            "chapter_string": chapter_info,
            "chapter_id"    : info.get("id", 0),
            "chapter_type"  : kind,
            "official"      : (kind.lower() == "official"),
            "title"         : info.get("name") or "",
            "lang"          : info.get("language"),
            "date"          : self.parse_timestamp(created),
        }

    def request_api(self, endpoint, params=None):
        path = "/api/v2" + endpoint
        if params:
            path = f"{path}?{text.build_query(params)}"
        vrf = self.utils("vrf").generate(path)
        sep = "&" if "?" in path else "?"
        response = self.request(self.root + path + sep + "vrf=" + vrf, headers={
            "Accept": "application/json",
            "X-Requested-With": "XMLHttpRequest",
        })
        if response.headers.get("x-enc"):
            body = self.utils("vrf").decrypt(response.content)
            return util.json_loads(body.decode())
        return util.json_loads(response.text)


class MangafireChapterExtractor(MangafireBase, ChapterExtractor):
    """Extractor for mangafire manga chapters"""
    directory_fmt = (
        "{category}", "{manga}",
        "{volume:?v/ />02}{chapter:?c//>03}{chapter_minor:?//}{title:?: //}")
    filename_fmt = (
        "{manga}{volume:?_v//>02}{chapter:?_c//>03}{chapter_minor:?//}_"
        "{page:>03}.{extension}")
    archive_fmt = (
        "{manga_id}_{chapter_id}_{page}")
    pattern = (BASE_PATTERN + r"/(?:title|manga)/(\w+)[\w-]*"
               r"/(chapter|volume)/([^/?#]+)")
    example = "https://mangafire.to/title/ID-MANGA/chapter/abc123"

    def metadata(self, _):
        manga_id, kind, chapter_id = self.groups

        try:
            ch = self.request_api(f"/{kind}s/{chapter_id}")["data"]
            pages = ch.pop("pages")
            if isinstance(pages, dict):
                pages = pages.get("items") or ()
            self.pages = pages
        except self.exc.HttpError as exc:
            if exc.status != 404:
                raise
            raise self.exc.NotFoundError("chapter")
        except Exception:
            raise self.exc.NotFoundError("chapter")

        if kind == "volume":
            ch["type"] = "volume"

        return {
            **self.cache(self._manga_info, manga_id),
            **self._chapter_info(ch),
        }

    def images(self, page):
        return [
            (page.pop("url"), page)
            for page in self.pages
        ]


class MangafireMangaExtractor(MangafireBase, MangaExtractor):
    """Extractor for mangafire manga"""
    chapterclass = MangafireChapterExtractor
    pattern = BASE_PATTERN + r"/(?:title|manga)/(\w+)"
    example = "https://mangafire.to/title/ID-MANGA"

    def chapters(self, page):
        manga_id = self.groups[0]
        manga = self.cache(self._manga_info, manga_id)
        base = f"{self.root}{manga['url']}/chapter/"

        endpoint = f"/titles/{manga_id}/chapters"
        params = {
            "language": self.config("lang") or "en",
            "limit": "200",
            "order": "desc",
            "page" : 1,
            "sort" : "number",
        }

        results = []
        while True:
            data = self.request_api(endpoint, params)
            items = data.get("data")
            meta = data.get("meta") or {}
            if isinstance(items, dict):
                meta = items.get("meta") or meta
                items = items.get("items") or ()
            elif items is None:
                items = data.get("items") or ()

            for ch in items:
                results.append((base + str(ch["id"]), {
                    **manga,
                    **self._chapter_info(ch),
                }))

            if not items or not (meta.get("has_more") or meta.get("hasNext")):
                break
            params["page"] += 1
        return results
