# -*- coding: utf-8 -*-

# Copyright 2022-2026 Mike Fährmann
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://webmshare.com/"""

from .common import Extractor, Message
from .. import text


class WebmshareExtractor(Extractor):
    """Base class for webmshare extractors"""
    category = "webmshare"
    root = "https://webmshare.com"


class WebmshareSearchExtractor(WebmshareExtractor):
    """Extractor for webmshare search results"""
    subcategory = "search"
    pattern = r"(?:https?://)?webmshare\.com/results\?q=([^&#]+)"
    example = "https://webmshare.com/results?q=QUERY"

    def items(self):
        query = self.groups[0]
        tags = text.unquote(query)
        page = self.request(f"{self.root}/results?q={query}").text

        if not tags.strip():
            self.log.warning("Empty search query")

        data = {
            "_extractor" : WebmshareVideoExtractor,
            "search_tags": tags,
        }

        base = self.root + "/"
        for video_id in text.extract_iter(page, '<a href="/', '"'):
            if video_id.isalnum():
                yield Message.Queue, base + video_id, data


class WebmshareVideoExtractor(WebmshareExtractor):
    """Extractor for webmshare videos"""
    subcategory = "video"
    filename_fmt = "{id}{title:? //}.{extension}"
    archive_fmt = "{id}"
    pattern = (r"(?:https?://)?(?:s\d+\.)?webmshare\.com"
               r"/(?:play/|download-webm/)?(\w{3,})")
    example = "https://webmshare.com/_ID_"

    def items(self):
        video_id = self.groups[0]
        url = f"{self.root}/{video_id}"
        page = self.request(url).text

        if 'name="verify_age"' in page:
            page = self._confirm_age(url, page)

        ld = self._extract_jsonld(page)
        title = text.unescape(ld.get("name") or "")
        if title in (video_id, "webmshare"):
            title = ""

        stats = ld.get("interactionStatistic") or {}
        if stats.__class__ is dict:
            views = stats.get("userInteractionCount")
        else:
            views = None

        data = {
            "title"    : title,
            "thumb"    : ld.get("thumbnailUrl") or "",
            "url"      : ld.get("contentUrl") or "",
            "width"    : text.parse_int(ld.get("width")),
            "height"   : text.parse_int(ld.get("height")),
            "date"     : self.parse_datetime_iso(ld.get("uploadDate")),
            "views"    : text.parse_int(views),
            "id"       : video_id,
            "filename" : video_id,
            "extension": "webm",
        }

        yield Message.Directory, "", data
        yield Message.Url, data["url"], data

    def _confirm_age(self, url, page):
        token = text.extr(page, 'name="csrfmiddlewaretoken" value="', '"')
        data = {
            "csrfmiddlewaretoken": token,
            "verify_age"         : "true",
        }
        headers = {
            "Origin" : self.root,
            "Referer": url,
        }
        return self.request(
            url, method="POST", headers=headers, data=data).text
