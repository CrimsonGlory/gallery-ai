# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import webmshare


__tests__ = (
{
    "#url"     : "https://webmshare.com/O9mWY",
    "#class"   : webmshare.WebmshareVideoExtractor,
    "#results" : "https://webmshare.com/media/stream/O9mWY/",

    "date"     : "dt:2022-12-05 02:25:51",
    "extension": "webm",
    "filename" : "O9mWY",
    "height"   : 568,
    "id"       : "O9mWY",
    "thumb"    : "https://webmshare.com/media/thumb/O9mWY/",
    "title"    : "Yeah buddy over here",
    "url"      : "https://webmshare.com/media/stream/O9mWY/",
    "views"    : int,
    "width"    : 320,
},

{
    "#url"     : "https://s1.webmshare.com/zBGAg.webm",
    "#class"   : webmshare.WebmshareVideoExtractor,
    "#results" : "https://webmshare.com/media/stream/zBGAg/",

    "date"  : "dt:2018-12-07 20:29:46",
    "height": 1080,
    "id"    : "zBGAg",
    "thumb" : "https://webmshare.com/media/thumb/zBGAg/",
    "title" : "",
    "url"   : "https://webmshare.com/media/stream/zBGAg/",
    "views" : int,
    "width" : 1920,
},

{
    "#url"     : "https://webmshare.com/play/zBGAg",
    "#class"   : webmshare.WebmshareVideoExtractor,
},

{
    "#url"     : "https://webmshare.com/download-webm/zBGAg",
    "#class"   : webmshare.WebmshareVideoExtractor,
},

{
    "#url"     : "https://webmshare.com/oO9Z0",
    "#comment" : "18+",
    "#class"   : webmshare.WebmshareVideoExtractor,
    "#results" : "https://webmshare.com/media/stream/oO9Z0/",

    "date"     : "dt:2026-06-23 03:24:38",
    "extension": "webm",
    "filename" : "oO9Z0",
    "height"   : 1440,
    "id"       : "oO9Z0",
    "thumb"    : "https://webmshare.com/media/thumb/oO9Z0/",
    "title"    : "めぐみん Bass Knight with Megumin",
    "url"      : "https://webmshare.com/media/stream/oO9Z0/",
    "views"    : int,
    "width"    : 2560,
},

{
    "#url"     : "https://webmshare.com/explore/?q=nature",
    "#class"   : webmshare.WebmshareSearchExtractor,
    "#results" : (
        "https://webmshare.com/jxa11",
        "https://webmshare.com/DeWDV",
        "https://webmshare.com/93GOD",
        "https://webmshare.com/RyoEW",
        "https://webmshare.com/3jODz",
        "https://webmshare.com/ZQ4GJ",
        "https://webmshare.com/6jLQ1",
        "https://webmshare.com/WWNwd",
    ),

    "search_tags": "nature",
},

{
    "#url"     : "https://webmshare.com/results?q=nature",
    "#class"   : webmshare.WebmshareSearchExtractor,
},

)
