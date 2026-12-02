# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://files.fm/"""

from .common import Extractor, Message
from .. import text


BASE_PATTERN = r"(?:https?://)?(?:(?:\w+\.)?(?:files\.fm|failiem\.lv))"


class FilesfmFolderExtractor(Extractor):
    """Extractor for files.fm shared folders"""
    category = "filesfm"
    subcategory = "folder"
    root = "https://files.fm"
    directory_fmt = ("{category}", "{folder[name]} ({folder[id]})")
    filename_fmt = "{filename}.{extension}"
    archive_fmt = "{folder[id]}_{id}"
    pattern = BASE_PATTERN + r"/u/([^/?#]+)"
    example = "https://files.fm/u/abcdefgh"

    def items(self):
        folder_id = self.groups[0]
        recursive = self.config("recursive", True)
        files = list(self._list_files(folder_id, recursive))
        files.sort(key=lambda f: f.get("name") or f.get("hash") or "")

        folder = {
            "id"   : folder_id,
            "name" : folder_id,
            "count": len(files),
        }
        yield Message.Directory, "", {"folder": folder}

        referer = f"{self.root}/u/{folder_id}"
        headers = {"Referer": referer}

        for num, file in enumerate(files, 1):
            name = file.get("name") or file.get("hash") or str(num)
            file = text.nameext_from_name(name, file)
            file["num"] = num
            file["count"] = folder["count"]
            file["folder"] = folder
            file["id"] = file.get("hash") or file.get("id")
            file["_http_headers"] = headers
            url = f"{self.root}/down.php?i={file['hash']}"
            yield Message.Url, url, file

    def _list_files(self, folder_hash, recursive):
        url = f"{self.root}/api/get_file_list_for_upload.php"
        items = self.request_json(url, params={
            "hash"           : folder_hash,
            "include_folders": "1",
        })
        if items.__class__ is not list:
            raise self.exc.AbortExtraction(
                f"Unexpected file list response for '{folder_hash}'")

        for item in items:
            itype = (item.get("type") or "file").lower()
            if itype == "folder":
                if recursive:
                    yield from self._list_files(item["hash"], True)
                continue
            yield item
