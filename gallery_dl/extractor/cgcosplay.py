# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://cgcosplay.org/"""

import re

from .. import text, util
from .common import Extractor, Message

BASE_PATTERN = r"(?:https?://)?(?:www\.)?cgcosplay\.org"


class CgcosplayExtractor(Extractor):
    """Base class for cgcosplay extractors"""

    category = "cgcosplay"
    root = "https://cgcosplay.org"
    directory_fmt = ("{category}", "{post_id} {title}")
    filename_fmt = "{num:>03} {filename[:180]}.{extension}"
    archive_fmt = "{post_id}_{num}"
    request_interval = (0.5, 1.5)


class CgcosplayPostExtractor(CgcosplayExtractor):
    """Extractor for individual cgcosplay posts"""

    subcategory = "post"
    pattern = BASE_PATTERN + r"/(\d+)/?"
    example = "https://cgcosplay.org/212600/"

    def items(self):
        page = self.request(self.url, notfound=self.subcategory).text

        # title (heading may close as '</h2 >' with a space)
        title = text.unescape(
            re.sub(
                r"<[^>]+>",
                "",
                text.extr(page, '<h2 class="elementor-heading-title', "</h2'"),
            )
        ).strip()
        if not title:
            title = text.unescape(text.extr(page, "<title>", "</title>"))
            title = title.replace(" – CG Cosplay", "").strip()

        # date (e.g. 'March 8, 2025')
        date = self.parse_datetime(
            text.unescape(text.extr(page, "<time>", "</time>")).strip(), "%B %d, %Y"
        )

        # description
        description = text.unescape(
            text.extr(page, '<meta name="description" content="', '"')
        )

        # categories (from the page info blocks)
        categories = []
        for block in text.extract_iter(page, 'itemprop="about"', "</li>"):
            categories.extend(
                re.findall(r'href="https://cgcosplay\.org/category/([^"/]+)/"', block)
            )
        categories = [text.unescape(name) for name in util.unique(categories)]

        # tags
        tags = [
            text.unescape(name)
            for name in util.unique(
                re.findall(r'href="https://cgcosplay\.org/tag/([^"/]+)/"', page)
            )
        ]

        data = {
            "post_id": text.parse_int(self.groups[0]),
            "title": title,
            "date": date,
            "description": description,
            "categories": categories,
            "tags": tags,
        }

        # images from the elementor image-gallery widgets
        urls = []
        for figure in text.extract_iter(
            page, "<figure class='gallery-item'", "</figure>"
        ):
            url = text.extr(figure, 'src="', '"')
            if url and "wp-content/uploads/" in url:
                urls.append(url)
        urls = list(util.unique(urls))
        data["count"] = len(urls)

        yield Message.Directory, "", data
        for data["num"], url in enumerate(urls, 1):
            yield Message.Url, url, text.nameext_from_url(url, data)
