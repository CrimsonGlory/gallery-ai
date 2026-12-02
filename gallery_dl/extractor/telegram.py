# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://t.me/"""

from .common import Extractor, Message
from .. import text


class TelegramUserExtractor(Extractor):
    """Extractor for Telegram profile pictures"""
    category = "telegram"
    subcategory = "user"
    root = "https://t.me"
    directory_fmt = ("{category}", "{username}")
    filename_fmt = "{username}.{extension}"
    archive_fmt = "{username}"
    pattern = (
        r"(?:https?://)?(?:www\.)?(?:t\.me|telegram\.me|telegram\.dog)"
        r"/(?:s/)?"
        r"(?!(?:share|proxy|socks|joinchat|addstickers|addemoji|"
        r"addtheme|login|boost|iv|setlanguage|c)\b)"
        r"([A-Za-z]\w{3,31})/?(?:$|[?#])"
    )
    example = "https://t.me/telegram"

    def items(self):
        username = self.groups[0]
        page_url = f"{self.root}/{username}"
        page = self.request(page_url).text

        photo = (
            text.extr(page, 'class="tgme_page_photo_image" src="', '"') or
            text.extr(page, 'property="og:image" content="', '"')
        )
        title = text.unescape(
            text.extr(page, 'property="og:title" content="', '"') or
            text.remove_html(text.extr(
                page, 'class="tgme_page_title">', "</div>"))
        ).strip()

        if not photo or "telegram.org/img/" in photo:
            self.log.warning("No profile picture for '%s'", username)
            return

        file = text.nameext_from_url(photo, {
            "username": username,
            "title"   : title,
            "id"      : username,
        })
        if not file.get("extension"):
            file["extension"] = "jpg"
        if file.get("filename") in {"", "file"}:
            file["filename"] = username

        yield Message.Directory, "", file
        yield Message.Url, text.unescape(photo), file
