# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import filesfm
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://files.fm/u/98a5ebg8yy2fb3vm",
    "#comment" : "expired share (storage period ended 2026-12-10)",
    "#class"   : filesfm.FilesfmFolderExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://files.fm/u/demo",
    "#comment" : "public demo folder",
    "#class"   : filesfm.FilesfmFolderExtractor,
    "#pattern" : r"https://files\.fm/down\.php\?i=\w+",
    "#count"   : range(20, 80),

    "extension": str,
    "filename" : str,
    "name"     : str,
    "hash"     : str,
    "folder"   : {
        "id"   : "demo",
        "count": range(20, 80),
    },
},

{
    "#url"     : "https://files.fm/u/abcdefgh",
    "#class"   : filesfm.FilesfmFolderExtractor,
},

)
