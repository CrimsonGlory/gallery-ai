# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://www.photo-pick.com/"""

from .common import Extractor, Message
from .. import text


class PhotopickAlbumExtractor(Extractor):
    """Extractor for Photo-Pick shared albums"""
    category = "photopick"
    subcategory = "album"
    root = "https://www.photo-pick.com"
    directory_fmt = ("{category}", "{album_title} ({link_id})")
    filename_fmt = "{filename}.{extension}"
    archive_fmt = "{album_id}_{id}"
    pattern = (r"(?:https?://)?(?:www\.)?photo-pick\.com"
               r"/online/([^/?#]+)\.link")
    example = "https://www.photo-pick.com/online/AbCdEfGh.link"

    def items(self):
        link_id = self.groups[0]
        page_url = f"{self.root}/online/{link_id}.link"
        page = self.request(page_url).text

        album_id = (text.extr(page, "var albumId = '", "'") or
                    text.extr(page, 'var albumId = "', '"'))
        html_link = (text.extr(page, "var linkId = '", "'") or
                     text.extr(page, 'var linkId = "', '"') or link_id)
        invitation = (text.extr(page, "var invitationSessionId = '", "'") or
                      text.extr(page, 'var invitationSessionId = "', '"'))
        if not album_id:
            raise self.exc.AbortExtraction("Unable to extract album ID")

        meta_url = (f"{self.root}/online/api/internal/albums/"
                    f"{album_id}/metadataByLink/false/960")
        if invitation and invitation != "null":
            meta_url += f"?invitationSessionId={invitation}"

        headers = {
            "Accept"           : "application/json, text/plain, */*",
            "If-Modified-Since": "0",
            "Referer"          : page_url,
            "Origin"           : self.root,
            "Sec-Fetch-Dest"   : "empty",
            "Sec-Fetch-Mode"   : "cors",
            "Sec-Fetch-Site"   : "same-origin",
        }
        data = self.request_json(meta_url, headers=headers)

        images = data.get("imagesMetadata") or ()
        album = {
            "album_id"         : album_id,
            "album_title"      : data.get("albumTitle") or link_id,
            "album_description": data.get("albumDescription") or "",
            "link_id"          : html_link,
            "count"            : len(images),
        }
        yield Message.Directory, "", album

        for num, image in enumerate(images, 1):
            image_id = image.get("id")
            itype = (image.get("type") or "IMAGE").upper()
            if itype == "VIDEO":
                url = (f"{self.root}/online/api/v1/albums/video/"
                       f"{image_id}.mp4")
                name = (image.get("name") or image_id) + ".mp4"
            else:
                url = f"{self.root}/online/api/v1/albums/{image_id}.jpg"
                name = (image.get("name") or image_id) + ".jpg"

            file = text.nameext_from_name(name, {
                "id"     : image_id,
                "name"   : image.get("name"),
                "width"  : image.get("w") or image.get("width"),
                "height" : image.get("h") or image.get("height"),
                "type"   : itype.lower(),
                "num"    : num,
                "count"  : album["count"],
            })
            file.update(album)
            yield Message.Url, url, file
