# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://girlsreleased.com/"""

from .common import Extractor, Message
from .. import text
import itertools

BASE_PATTERN = r"(?:https?://)?(?:www\.)?girlsreleased\.com"


class GirlsreleasedExtractor(Extractor):
    """Base class for girlsreleased extractors"""
    category = "girlsreleased"
    root = "https://girlsreleased.com"
    request_interval = 0.5
    request_interval_min = 0.2

    def items(self):
        data = {"_extractor": GirlsreleasedSetExtractor}
        base = self.root + "/set/"
        for set in self._pagination():
            yield Message.Queue, base + str(set[0]), data

    def _pagination(self):
        base = f"{self.root}/api/0.3/sets/{self._path}/{self.groups[0]}/page/"
        for pnum in itertools.count():
            sets = self.request_json(base + str(pnum))["sets"]
            if not sets:
                return

            yield from sets[1:] if pnum else sets
            if len(sets) < 80:
                return


class GirlsreleasedSetExtractor(GirlsreleasedExtractor):
    """Extractor for girlsreleased galleries"""
    subcategory = "set"
    pattern = BASE_PATTERN + r"/set/(\d+)"
    example = "https://girlsreleased.com/set/12345"

    def items(self):
        url = f"{self.root}/api/0.3/set/{self.groups[0]}"
        # 0.3 payload: [id, name, _, site, images, models]
        json = self.request_json(url)["set"]
        set_id, title, _, site, images, models = json[:6]
        data = {
            "title": title or str(set_id),
            "id": set_id,
            "site": site,
            "model": [model for _, model in models],
            "count": len(images),
            "url": f"{self.root}/set/{set_id}",
        }
        yield Message.Directory, "", data
        for data["num"], image in enumerate(images, 1):
            text.nameext_from_name(image[5], data)
            yield Message.Queue, image[3], data


class GirlsreleasedModelExtractor(GirlsreleasedExtractor):
    """Extractor for girlsreleased models"""
    subcategory = _path = "model"
    pattern = BASE_PATTERN + r"/model/(\d+(?:/[^/?#]+/[^/?#]+)*)"
    example = "https://girlsreleased.com/model/12345/MODEL"


class GirlsreleasedSiteExtractor(GirlsreleasedExtractor):
    """Extractor for girlsreleased sites"""
    subcategory = _path = "site"
    pattern = BASE_PATTERN + r"/site/([^/?#]+(?:/[^/?#]+/[^/?#]+)*)"
    example = "https://girlsreleased.com/site/SITE"
