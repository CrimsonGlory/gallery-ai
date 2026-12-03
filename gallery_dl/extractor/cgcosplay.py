# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://cgcosplay.org/"""

from .common import Extractor, Message
from .. import text, util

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
    pattern = BASE_PATTERN + r"/(\d+)"
    example = "https://cgcosplay.org/212600/"

    def items(self):
        post_id = self.groups[0]
        url = f"{self.root}/{post_id}/"
        page = self.request(url, notfound=self.subcategory).text
        extr = text.extract_from(page)

        descr = extr('name="description" content="', '"')
        title = (extr("<h2", "<") or
                 extr("<title", "<").replace(" – CG Cosplay", ""))
        categories = text.extract_iter(
            extr('itemprop="about"', "</li>"),
            'href="https://cgcosplay.org/category/', "/")
        date = extr('<time>', '<')
        tags = text.extract_iter(
            extr('itemprop="about"', "</li>"),
            'href="https://cgcosplay.org/tag/', "/")
        date = f"{date} {extr('<time>', '<')}"

        data = {
            "post_id": text.parse_int(post_id),
            "title"  : text.unescape(title[title.find(">")+1:].strip()),
            "date"   : self.parse_datetime(date, "%B %d, %Y %I:%M %p"),
            "tags"   : [text.unquote(t) for t in tags],
            "categories" : [text.unquote(c) for c in categories],
            "description": text.unescape(descr),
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
