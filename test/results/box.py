# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import box
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://app.box.com/s/hok9nxkavj9jnosve1ifk90306yb6978",
    "#comment" : "removed shared link",
    "#class"   : box.BoxSharedExtractor,
    "#exception": exception.HttpError,
},

{
    "#url"     : "https://app.box.com/s/53auzqp2sdx2ki9dl8kw",
    "#comment" : "shared image",
    "#class"   : box.BoxSharedExtractor,
    "#pattern" : r"https://public\.boxcloud\.com/api/2\.0/files/\d+/content",
    "#count"   : 1,

    "extension"  : "jpg",
    "filename"   : "HIE-1414489162-070001",
    "name"       : "HIE-1414489162-070001.jpg",
    "id"         : "22329213663",
    "shared_name": "53auzqp2sdx2ki9dl8kw",
},

{
    "#url"     : "https://app.box.com/s/abcdefghijklmnop",
    "#class"   : box.BoxSharedExtractor,
},

)
