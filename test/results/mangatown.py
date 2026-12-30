# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import mangatown
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://www.mangatown.com/manga/kimetsu_no_yaiba/c001/",
    "#comment" : "removed series",
    "#class"   : mangatown.MangatownChapterExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://www.mangatown.com/manga/kimetsu_no_yaiba/c001/1.html",
    "#comment" : "removed series",
    "#class"   : mangatown.MangatownChapterExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://www.mangatown.com/manga/kimetsu_no_yaiba/",
    "#comment" : "removed series",
    "#class"   : mangatown.MangatownMangaExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://www.mangatown.com/manga/amai_seikatsu/c001/",
    "#class"   : mangatown.MangatownChapterExtractor,
    "#pattern" : r"https://zjcdn\.manga(?:here\.org|town\.com)/.*",
    "#count"   : ">= 20",

    "chapter"      : 1,
    "chapter_id"   : 242161,
    "chapter_minor": "",
    "count"        : 35,
    "page"         : range(1, 35),
    "extension"    : "jpg",
    "filename"     : str,
    "lang"         : "en",
    "language"     : "English",
    "manga"        : "Amai Seikatsu",
    "manga_id"     : 14723,
    "volume"       : 0,

},

{
    "#url"     : "https://www.mangatown.com/manga/amai_seikatsu/c001/1.html",
    "#class"   : mangatown.MangatownChapterExtractor,
    "#pattern" : r"https://zjcdn\.manga(?:here\.org|town\.com)/.*",
},

{
    "#url"     : "http://www.mangatown.com/manga/amai_seikatsu/c001/",
    "#class"   : mangatown.MangatownChapterExtractor,
},

{
    "#url"     : "https://www.mangatown.com/manga/amai_seikatsu/",
    "#class"   : mangatown.MangatownMangaExtractor,
    "#pattern" : mangatown.MangatownChapterExtractor.pattern,
    "#count"   : ">= 100",

    "chapter"  : int,
    "chapter_minor": str,
    "date"     : str,
    "lang"     : "en",
    "language" : "English",
    "manga"    : "Amai Seikatsu",
    "title"    : str,

},

{
    "#url"     : "http://www.mangatown.com/manga/amai_seikatsu/",
    "#class"   : mangatown.MangatownMangaExtractor,
},

)
