# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import box


__tests__ = (
{
    "#url"     : "https://app.box.com/s/hok9nxkavj9jnosve1ifk90306yb6978",
    "#comment" : "shared image served as a preview representation blob",
    "#class"   : box.BoxSharedExtractor,
    "#pattern" : r"https://public\.boxcloud\.com/api/2\.0/internal_files/\d+/versions/\d+/representations/jpg_paged_2048x2048/content/1\.jpg\?shared_link=",
    "#count"   : 1,
    "#sha1_content": "631a74944e80cd8701a234c33eb6f3865655c464",

    "extension"  : "jpeg",
    "filename"   : "Mel_a",
    "name"       : "Mel_a.jpeg",
    "id"         : "2583583446468",
    "shared_name": "hok9nxkavj9jnosve1ifk90306yb6978",
},

{
    "#url"     : "https://app.box.com/s/abcdefghijklmnop",
    "#class"   : box.BoxSharedExtractor,
},

)
