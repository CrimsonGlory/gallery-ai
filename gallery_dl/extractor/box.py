# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""Extractors for https://app.box.com/"""

from .common import Extractor, Message
from .. import text, util


BASE_PATTERN = r"(?:https?://)?(?:[\w-]+\.)*box\.com"


class BoxSharedExtractor(Extractor):
    """Extractor for Box shared files and folders"""
    category = "box"
    subcategory = "shared"
    root = "https://app.box.com"
    directory_fmt = ("{category}", "{shared_name}")
    filename_fmt = "{filename}.{extension}"
    archive_fmt = "{shared_name}_{id}"
    pattern = BASE_PATTERN + r"/s/([a-z0-9]+)(?:/file/(\d+))?"
    example = "https://app.box.com/s/abcdefghijklmnop"

    def items(self):
        shared_name, file_id = self.groups
        page_url = f"{self.root}/s/{shared_name}"
        if file_id:
            page_url += f"/file/{file_id}"

        page = self.request(page_url).text
        token = text.extr(page, 'var token = "', '"')
        post = self._js_json(page, "Box.postStreamData = ")
        pref = self._js_json(page, "Box.prefetchedData = ")

        shared = post.get("/app-api/enduserapp/shared-item") or {}
        shared_name = shared.get("sharedName") or shared_name
        item_type = shared.get("itemType") or "file"
        item_id = shared.get("itemID")

        files = []
        preview = pref.get("preview_metadata")
        if preview:
            files.append(preview)
        elif item_type == "folder":
            files.extend(self._folder_items(post, item_id, shared_name))
        elif item_id:
            files.append({"id": item_id, "name": shared_name})

        count = len(files)
        yield Message.Directory, "", {
            "shared_name": shared_name,
            "item_type"  : item_type,
            "count"      : count,
        }

        headers = {}
        if token:
            headers["Authorization"] = "Bearer " + token
        shared_link = f"{self.root}/s/{shared_name}"

        for num, file in enumerate(files, 1):
            file = self._prepare_file(file, shared_name, shared_link)
            if not file.get("url"):
                self.log.warning(
                    "Unable to resolve download URL for '%s'",
                    file.get("name") or file.get("id"))
                continue
            file["num"] = num
            file["count"] = count
            file["shared_name"] = shared_name
            file["_http_headers"] = headers
            yield Message.Url, file["url"], file

    def _folder_items(self, post, item_id, shared_name):
        key = f"/app-api/enduserapp/item/d_{item_id}"
        items = (post.get(key) or {}).get("items") or ()
        results = []
        for item in items:
            if (item.get("type") or "").lower() != "file":
                continue
            fid = item.get("id")
            page = self.request(
                f"{self.root}/s/{shared_name}/file/{fid}").text
            pref = self._js_json(page, "Box.prefetchedData = ")
            preview = pref.get("preview_metadata")
            if preview:
                results.append(preview)
            else:
                results.append(item)
        return results

    def _prepare_file(self, file, shared_name, shared_link):
        name = file.get("name") or str(file.get("id") or shared_name)
        data = text.nameext_from_name(name, {
            "id"  : str(file.get("id") or ""),
            "name": name,
            "size": file.get("size") or file.get("itemSize"),
            "sha1": file.get("sha1"),
        })
        if fv := file.get("file_version"):
            data["version_id"] = fv.get("id")
        data["url"] = self._download_url(file, shared_link)
        return data

    def _download_url(self, file, shared_link):
        perms = file.get("permissions") or {}
        original = file.get("authenticated_download_url")
        if perms.get("can_download") and original:
            return original

        entries = (file.get("representations") or {}).get("entries") or ()
        best = None
        best_score = -1
        for entry in entries:
            state = (entry.get("status") or {}).get("state")
            if state not in (None, "success"):
                continue
            dims = (entry.get("properties") or {}).get("dimensions") or "0x0"
            w, _, h = dims.partition("x")
            score = text.parse_int(w) * text.parse_int(h)
            if score >= best_score:
                best = entry
                best_score = score

        if not best:
            return None

        template = (best.get("content") or {}).get("url_template") or ""
        paged = (best.get("properties") or {}).get("paged") == "true"
        asset = "1.jpg" if paged else ""
        url = template.replace("{+asset_path}", asset).replace(
            "{asset_path}", asset)
        if not url:
            return None
        sep = "&" if "?" in url else "?"
        return (f"{url}{sep}shared_link={text.quote(shared_link, safe='')}"
                f"&box_client_name=box-content-preview")

    def _js_json(self, page, prefix):
        pos = page.find(prefix)
        if pos < 0:
            return {}
        pos += len(prefix)
        while pos < len(page) and page[pos] in " \t\n":
            pos += 1
        if pos >= len(page) or page[pos] != "{":
            return {}
        depth = 0
        in_str = False
        esc = False
        for i in range(pos, len(page)):
            ch = page[i]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
                continue
            if ch == '"':
                in_str = True
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
                if not depth:
                    try:
                        return util.json_loads(page[pos:i + 1])
                    except Exception:
                        return {}
        return {}
