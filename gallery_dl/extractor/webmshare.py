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

    def _init(self):
        self.cookies.set("nsfw", "on", domain="webmshare.com")
        self.cookies.set(
            "age_ok", "1:1xiri9:06SFd5EFSmPO5cCwnFE29mZhwsiF5C96o8Zc2NfjBVE",
            domain="webmshare.com")


class WebmshareSearchExtractor(WebmshareExtractor):
    """Extractor for webmshare search results"""
    subcategory = "search"
    pattern = r"(?:https?://)?webmshare\.com/(?:explore|results)/?\?q=([^&#]+)"
    example = "https://webmshare.com/explore/?q=QUERY"

    def items(self):
        tags = text.unquote(self.groups[0])
        if not tags.strip():
            self.log.warning("Empty search query")

        url = self.root + "/api/search/results/"
        params = {"q": tags, "page": 1}

        if self.config("nsfw"):
            params["nsfw"] = "true"

        data = {
            "_extractor" : WebmshareVideoExtractor,
            "search_tags": tags,
        }

        base = self.root + "/"
        while True:
            page = self.request(url, params=params).text

            cnt = 0
            for video_id in text.extract_iter(page, '<a href="/', '"'):
                cnt += 1
                yield Message.Queue, base + video_id, data

            if cnt < 20:  # max 24 results per page
                break
            params["page"] += 1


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

        try:
            data = self._extract_jsonld(page)
        except ValueError:
            body = {
                "csrfmiddlewaretoken": text.unescape(text.extr(
                    page, 'name="csrfmiddlewaretoken" value="', '"')),
                "verify_age": "true",
            }
            response = self.request(url, method="POST", data=body)
            data = self._extract_jsonld(response.text)

        post = {
            "title" : data.get("name"),
            "thumb" : data.get("thumbnailUrl"),
            "url"   : data.get("contentUrl"),
            "width" : data.get("width"),
            "height": data.get("height"),
            "date"  : self.parse_datetime_iso(data.get("uploadDate")),
            "id"       : video_id,
            "filename" : video_id,
            "extension": "webm",
        }

        if stats := data.get("interactionStatistic"):
            post["views"] = stats["userInteractionCount"]

        if post["title"] == video_id:
            post["title"] = ""

        yield Message.Directory, "", post
        yield Message.Url, post["url"], post
