# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://leakgallery.com"""

from .common import Extractor, Message
from .. import text

BASE_PATTERN = r"(?:https?://)?(?:www\.)?leakgallery\.com"


class LeakgalleryExtractor(Extractor):
    category = "leakgallery"
    directory_fmt = ("{category}", "{creator}")
    filename_fmt = "{id}_{filename}.{extension}"
    archive_fmt = "{creator}_{id}"
    root = "https://leakgallery.com"
    root_api = "https://api.leakgallery.com"

    def request_json(self, url, **kwargs):
        token = self.cache(self._extract_app_token, _key=None, _exp=720)
        if token:
            headers = kwargs.get("headers")
            if not headers:
                kwargs["headers"] = headers = {}
            headers["X-App-Token"] = token
        return Extractor.request_json(self, url, **kwargs)

    def _extract_app_token(self):
        self.log.debug("Refreshing APP_TOKEN")
        page = self.request(self.root + "/").text
        token = text.extr(page, '"APP_TOKEN":"', '"')
        if not token:
            self.log.warning("Unable to extract APP_TOKEN")
        return token

    def _yield_media_items(self, medias, creator=None, seen=None):
        if seen is None:
            seen = set()
        for media in medias:
            path = media.get("file_path")
            if not path or path in seen:
                continue

            if creator is None:
                try:
                    media["creator"] = \
                        media["profile"]["username"] or "unknown"
                except Exception:
                    media["creator"] = "unknown"
            else:
                media["creator"] = creator

            ident = media.get("id")
            key = ((media["creator"], str(ident))
                   if ident is not None else None)
            if key is not None and key in seen:
                continue
            seen.add(path)
            if key is not None:
                seen.add(key)

            media["url"] = url = "https://cdn.leakgallery.com/" + path
            text.nameext_from_url(url, media)
            if "description" not in media:
                media["description"] = media.get("caption_description")
            if "likes" not in media:
                media["likes"] = media.get("likes_count")
            if "dislikes" not in media:
                media["dislikes"] = media.get("dislikes_count")
            if "views" not in media:
                media["views"] = media.get("views_count")
            if "date" not in media and (added := media.get("added")):
                media["date"] = self.parse_datetime(added, "%B %d, %Y")
            yield Message.Directory, "", media
            yield Message.Url, url, media

    def _pagination(self, type, base, params=None, creator=None, pnum=1):
        seen = set()
        while True:
            try:
                data = self.request_json(base + str(pnum), params=params)

                if not data:
                    return
                if "medias" in data:
                    data = data["medias"]
                    if not data or data.__class__ is not list:
                        return

                yield from self._yield_media_items(data, creator, seen)
                pnum += 1
            except Exception as exc:
                self.log.error("Failed to retrieve %s page %s: %s",
                               type, pnum, exc)
                return


class LeakgalleryUserExtractor(LeakgalleryExtractor):
    """Extractor for profile posts on leakgallery.com"""
    subcategory = "user"
    pattern = (
        BASE_PATTERN +
        r"/(?!trending-medias|most-liked|random/medias)([^/?#]+)"
        r"(?:/(Photos|Videos|All))?"
        r"(?:/(MostRecent|MostViewed|MostLiked))?/?$"
    )
    example = "https://leakgallery.com/creator"

    def items(self):
        creator, mtype, msort = self.groups
        base = f"{self.root_api}/profile/{creator}/"
        params = {
            "type": mtype or "All",
            "sort": msort or "MostRecent",
            "fake": "true",
            "tag": "0",
        }
        return self._pagination(creator, base, params, creator)


class LeakgalleryTrendingExtractor(LeakgalleryExtractor):
    """Extractor for trending posts on leakgallery.com"""
    subcategory = "trending"
    pattern = BASE_PATTERN + r"/trending-medias(?:/([\w-]+))?"
    example = "https://leakgallery.com/trending-medias/Week"

    def items(self):
        period = self.groups[0] or "Last-Hour"
        base = f"{self.root_api}/popular/media/{period}/"
        return self._pagination("trending", base)


class LeakgalleryMostlikedExtractor(LeakgalleryExtractor):
    """Extractor for most liked posts on leakgallery.com"""
    subcategory = "mostliked"
    pattern = BASE_PATTERN + r"/most-liked"
    example = "https://leakgallery.com/most-liked"

    def items(self):
        base = self.root_api + "/most-liked/"
        return self._pagination("most-liked", base)


class LeakgalleryPostExtractor(LeakgalleryExtractor):
    """Extractor for individual posts on leakgallery.com"""
    subcategory = "post"
    browser = "firefox"
    pattern = BASE_PATTERN + r"/([^/?#]+)/((?:[\w-]+-)?\d+)"
    example = "https://leakgallery.com/CREATOR/SLUG-12345"

    def items(self):
        creator, path = self.groups
        post_id = path.rsplit("-", 1)[-1]

        try:
            media = self.request_json(
                f"{self.root_api}/media/{post_id}")
            if media.get("file_path"):
                return self._yield_media_items((media,), creator)
        except Exception as exc:
            self.log.debug("API media lookup failed for %s: %s",
                           post_id, exc)

        return self._items_jsonld(creator, path, post_id)

    def _items_jsonld(self, creator, path, post_id):
        url = f"{self.root}/{creator}/{path}"
        try:
            page = self.request(url).text
            data = self._extract_jsonld(page)

            url = data["contentUrl"]
            creator_data = data.get("creator")
            if creator_data.__class__ is dict:
                creator = creator_data.get("name") or creator
            post = text.nameext_from_url(url, {
                "id"      : data.get("identifier", post_id),
                "creator" : creator,
                "date"    : self.parse_datetime_iso(data.get("datePublished")),
                "description": data.get("description"),
                "duration": data.get("duration"),
                "url"     : url,
            })
            stats = data.get("interactionStatistic")
            if stats.__class__ is list:
                for stat in stats:
                    itype = stat.get("interactionType") or ""
                    if itype.__class__ is dict:
                        itype = itype.get("@type") or ""
                    if itype.__class__ is str:
                        itype = itype.rsplit("/", 1)[-1]
                    count = stat.get("userInteractionCount")
                    if itype in {"WatchAction", "ViewAction"}:
                        post["views"] = count
                    elif itype == "LikeAction":
                        post["likes"] = count
                    elif itype == "DislikeAction":
                        post["dislikes"] = count
                if "views" not in post and stats:
                    post["views"] = stats[0].get("userInteractionCount")
                if "likes" not in post and len(stats) >= 2:
                    post["likes"] = stats[1].get("userInteractionCount")
                if "dislikes" not in post and len(stats) >= 3:
                    post["dislikes"] = stats[2].get("userInteractionCount")

            yield Message.Directory, "", post
            yield Message.Url, url, post
        except Exception as exc:
            self.log.error("Failed to extract post page %s/%s: %s",
                           creator, path, exc)
