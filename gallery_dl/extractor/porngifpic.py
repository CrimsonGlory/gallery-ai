# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://www.porngifpic.com/"""

from .common import Extractor, Message
from .. import text

BASE_PATTERN = r"(?:https?://)?(?:www\.)?porngifpic\.com"
ID_PATTERN = r"(?:[^/?#]+-)?([0-9a-f]{24})"
TRAILING_PATTERN = r"(?:[/?#]|$)"


class PorngifpicExtractor(Extractor):
    """Base class for porngifpic extractors"""
    category = "porngifpic"
    root = "https://www.porngifpic.com"
    api = root + "/api"
    directory_fmt = ("{category}",)
    filename_fmt = "{id}_{filename}.{extension}"
    archive_fmt = "{id}"

    def items(self):
        first = True

        for pin in self.pins():
            if first:
                first = False
                yield Message.Directory, "", {}

            url = pin["image"]
            data = self._pin_data(pin)
            yield Message.Url, url, text.nameext_from_url(url, data)

    def pins(self):
        raise NotImplementedError

    def _pagination(self, path, params=None, page_key="pg"):
        params = dict(params or {})
        page = 1

        while True:
            params[page_key] = page
            data = self.request_json(self.api + path, params=params)

            pins = data.get("pins") or ()
            if not pins:
                return
            yield from pins

            total_pages = data.get("totalPages")
            if total_pages is not None and page >= total_pages:
                return
            page += 1

    def _pin_data(self, pin):
        data = {
            "id"        : pin["_id"],
            "title"     : pin.get("title") or "",
            "tags"      : pin.get("tags") or [],
            "width"     : pin.get("width"),
            "height"    : pin.get("height"),
            "saves"     : pin.get("savesCount"),
            "media_type": pin.get("mediaType"),
        }

        if slug := pin.get("slug"):
            data["slug"] = slug

        if posted_by := pin.get("postedBy"):
            if posted_by.__class__ is dict:
                data["user"] = posted_by.get("username")
                data["user_id"] = posted_by.get("_id")
            else:
                data["user_id"] = posted_by

        if date := pin.get("createdAt"):
            data["date"] = self.parse_datetime_iso(date)

        return data


class PorngifpicPinExtractor(PorngifpicExtractor):
    """Extractor for individual pins on porngifpic.com"""
    subcategory = "pin"
    pattern = BASE_PATTERN + r"/pin/" + ID_PATTERN + TRAILING_PATTERN
    example = "https://www.porngifpic.com/pin/TITLE-0123456789abcdef01234567"

    def pins(self):
        pin_id = self.groups[0]
        return (self.request_json(
            f"{self.api}/pins/{pin_id}", notfound="pin"),)


class PorngifpicCategoryExtractor(PorngifpicExtractor):
    """Extractor for category listings on porngifpic.com"""
    subcategory = "category"
    directory_fmt = ("{category}", "{tag}")
    pattern = BASE_PATTERN + r"/category/([^/?#]+)" + TRAILING_PATTERN
    example = "https://www.porngifpic.com/category/Big%20Tits"

    def pins(self):
        tag = text.unquote(self.groups[0])
        self.kwdict["tag"] = tag
        return self._pagination("/pins", {"tags": tag})


class PorngifpicSearchExtractor(PorngifpicExtractor):
    """Extractor for search results on porngifpic.com"""
    subcategory = "search"
    directory_fmt = ("{category}", "search", "{search}")
    pattern = BASE_PATTERN + r"/search/([^/?#]+)" + TRAILING_PATTERN
    example = "https://www.porngifpic.com/search/blonde"

    def pins(self):
        term = text.unquote(self.groups[0])
        self.kwdict["search"] = term
        return self._pagination("/pins", {"search": term})


class PorngifpicUserExtractor(PorngifpicExtractor):
    """Extractor for user profiles on porngifpic.com"""
    subcategory = "user"
    directory_fmt = ("{category}", "{user}")
    pattern = BASE_PATTERN + r"/user-profile/([^/?#]+)" + TRAILING_PATTERN
    example = "https://www.porngifpic.com/user-profile/USER"

    def pins(self):
        user_id = self.groups[0]
        user = self.request_json(
            f"{self.api}/users/{user_id}", notfound="user")
        self.kwdict["user"] = user.get("username") or user_id
        self.kwdict["user_id"] = user_id
        # the user endpoints use 'page' instead of 'pg'
        return self._pagination(f"/users/{user_id}/pins", page_key="page")


class PorngifpicBoardExtractor(PorngifpicExtractor):
    """Extractor for boards on porngifpic.com"""
    subcategory = "board"
    directory_fmt = ("{category}", "{board}")
    pattern = BASE_PATTERN + r"/board/" + ID_PATTERN + TRAILING_PATTERN
    example = "https://www.porngifpic.com/board/TITLE-0123456789abcdef01234567"

    def pins(self):
        board_id = self.groups[0]
        page = 1

        while True:
            data = self.request_json(
                f"{self.api}/boards/{board_id}", params={"pg": page},
                notfound="board")

            if page == 1:
                board = data.get("board") or {}
                preview = data.get("boardPreview") or {}
                creator = board.get("creator") or {}
                self.kwdict.update({
                    "board"            : preview.get("name") or board_id,
                    "board_id"         : board_id,
                    "board_description": board.get("description"),
                    "board_creator"    : creator.get("username"),
                    "board_creator_id" : creator.get("_id"),
                })

            pins = data.get("pins") or ()
            if not pins:
                return
            yield from pins

            total_pages = data.get("totalPages")
            if total_pages is not None and page >= total_pages:
                return
            page += 1
