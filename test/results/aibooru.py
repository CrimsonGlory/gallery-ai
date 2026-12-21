# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import danbooru
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://aibooru.online/posts?tags=center_frills&z=1",
    "#category": ("Danbooru", "aibooru", "tag"),
    "#class"   : danbooru.DanbooruTagExtractor,
    "#pattern" : r"https://cdn\.aibooru\.download/original/[\w-]+\.\w+",
    "#count"   : range(100, 500),
},

{
    "#url"     : "https://aibooru.download/posts?tags=center_frills",
    "#category": ("Danbooru", "aibooru", "tag"),
    "#class"   : danbooru.DanbooruTagExtractor,
    "#pattern" : r"https://cdn\.aibooru\.download/original/[\w-]+\.\w+",
    "#count"   : range(100, 500),
},

{
    "#url"     : "https://safe.aibooru.online/posts?tags=center_frills",
    "#category": ("Danbooru", "aibooru", "tag"),
    "#class"   : danbooru.DanbooruTagExtractor,
},

{
    "#url"     : "https://general.aibooru.online/posts?tags=center_frills",
    "#category": ("Danbooru", "aibooru", "tag"),
    "#class"   : danbooru.DanbooruTagExtractor,
    "#exception": exception.HttpError,
},

{
    "#url"     : "https://aibooru.online/pools/1",
    "#category": ("Danbooru", "aibooru", "pool"),
    "#class"   : danbooru.DanbooruPoolExtractor,
},

{
    "#url"     : "https://aibooru.online/posts/1",
    "#category": ("Danbooru", "aibooru", "post"),
    "#class"   : danbooru.DanbooruPostExtractor,
    "#results" : "https://cdn.aibooru.download/original/Ew4VK4LcgKOx.png",
    "#sha1_content": "54d548743cd67799a62c77cbae97cfa0fec1b7e9",
},

{
    "#url"     : "https://aibooru.download/posts/1",
    "#category": ("Danbooru", "aibooru", "post"),
    "#class"   : danbooru.DanbooruPostExtractor,
    "#results" : "https://cdn.aibooru.download/original/Ew4VK4LcgKOx.png",
},

{
    "#url"     : "https://aibooru.online/posts/18315",
    "#comment" : "ugoira (#7630)",
    "#category": ("Danbooru", "aibooru", "post"),
    "#class"   : danbooru.DanbooruPostExtractor,
    "#options" : {"ugoira": True},
    "#results" : "https://cdn.aibooru.download/original/XUBEHypmjc8m.zip",

    "_ugoira_original"     : False,
    "_ugoira_frame_data[*]": {
        "file" : r"re:^0000\d\d\.jpg$",
        "delay": int,
    },
},

{
    "#url"     : "https://aibooru.online/explore/posts/popular",
    "#category": ("Danbooru", "aibooru", "popular"),
    "#class"   : danbooru.DanbooruPopularExtractor,
},

{
    "#url"     : "https://aibooru.online/posts/random?tags=center_frills&z=1",
    "#category": ("Danbooru", "aibooru", "random"),
    "#class"   : danbooru.DanbooruRandomExtractor,
    "#pattern" : "https://cdn.aibooru.download/original/.+",
    "#count"   : 1,

    "search_tags": "center_frills",
},

{
    "#url"     : "https://aibooru.online/posts/random",
    "#category": ("Danbooru", "aibooru", "random"),
    "#class"   : danbooru.DanbooruRandomExtractor,
    "#pattern" : "https://cdn.aibooru.download/original/.+",
    "#count"   : 1,

    "search_tags": "",
},

)
