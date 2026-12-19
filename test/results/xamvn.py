# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import xenforo


__tests__ = (
{
    "#url"     : "https://xamvn.help/threads/177023/page-5",
    "#comment" : "direct attachments from the site's CDN",
    "#category": ("xenforo", "xamvn", "thread"),
    "#class"   : xenforo.XenforoThreadExtractor,
    "#auth"    : True,

    "thread": {
        "id"   : "177023",
        "url"  : "https://xamvn.help/threads/177023/",
        "title": "hot ig Nguyễn Phạm Tú Uyên ai có tư liệu ko nó bán album xinh vc",
    },
},

{
    "#url"     : "https://xamvn.help/threads/177023/post-4957547",
    "#category": ("xenforo", "xamvn", "post"),
    "#class"   : xenforo.XenforoPostExtractor,
    "#auth"    : True,
    "#results" : "https://s2.rocketcdn.top/attachments/584/584285-b7d0e13dccd4.png",

    "count"    : 1,
    "num"      : 1,
    "type"     : "inline",
    "id"       : 584285,
    "filename" : "584285-b7d0e13dccd4",
    "extension": "png",

    "post": {
        "id"   : "4957547",
        "count": 1,
    },
    "thread": {
        "id"   : "177023",
        "title": str,
    },
},

)
