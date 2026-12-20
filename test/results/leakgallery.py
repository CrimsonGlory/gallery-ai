# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import leakgallery
FILE_PATTERN = r"https://cdn.leakgallery.com/content(\d*|-videos)/(user_batch/)?[^/?#]+/.+\.\w+$"


__tests__ = (
{
    "#url"    : "https://leakgallery.com/sophieraiin/12240",
    "#class"  : leakgallery.LeakgalleryPostExtractor,
    "#options": {"browser": "firefox"},
    "#results": "https://cdn.leakgallery.com/content-videos/sophieraiin/02cae8e311d158278d41_lgw.mp4",

    "id"     : 12240,
    "creator": "sophieraiin",
},

{
    "#url"     : "https://leakgallery.com/sophieraiin/sophie-rain-black-swimsuit-pool-pose-onlyfans-photo-23404684",
    "#class"   : leakgallery.LeakgalleryPostExtractor,
    "#results" : "https://cdn.leakgallery.com/content3/user_batch/sophieraiin/c230b270-3bde-4a62-8e9f-937146bdfbdf_1000034001.webp",

    "creator"    : "sophieraiin",
    "date"       : "dt:2026-12-19 23:00:00",
    "description": "Sophie Rain stands in a pool in a black swimsuit, her face and body matching the reference images exactly. OnlyFans photo.",
    "dislikes"   : int,
    "duration"   : None,
    "extension"  : "webp",
    "filename"   : "c230b270-3bde-4a62-8e9f-937146bdfbdf_1000034001",
    "id"         : 23404684,
    "likes"      : int,
    "url"        : "https://cdn.leakgallery.com/content3/user_batch/sophieraiin/c230b270-3bde-4a62-8e9f-937146bdfbdf_1000034001.webp",
    "views"      : int,
},

{
    "#url"    : "https://leakgallery.com/sophieraiin",
    "#class"  : leakgallery.LeakgalleryUserExtractor,
    "#pattern": r"https://cdn.leakgallery.com/content\d*/user_batch/sophieraiin/.+\.\w+$",
    "#range"  : "1-100",
    "#count"  : 100,

    "creator": "sophieraiin",
},

{
    "#url"    : "https://leakgallery.com/trending-medias/Week",
    "#class"  : leakgallery.LeakgalleryTrendingExtractor,
    "#pattern": FILE_PATTERN,
    "#range"  : "1-100",
    "#count"  : 100,
},

{
    "#url"    : "https://leakgallery.com/most-liked",
    "#class"  : leakgallery.LeakgalleryMostlikedExtractor,
    "#pattern": FILE_PATTERN,
    "#range"  : "1-100",
    "#count"  : 100,
},

)
