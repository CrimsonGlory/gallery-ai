# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import filesfm


__tests__ = (
{
    "#url"     : "https://files.fm/u/98a5ebg8yy2fb3vm",
    "#comment" : "shared folder with a video and an image",
    "#class"   : filesfm.FilesfmFolderExtractor,
    "#pattern" : r"https://files\.fm/down\.php\?i=\w+",
    "#count"   : 2,

    "extension": {"mp4", "jpg"},
    "filename" : {
        "InShot_20261125_092023168",
        "InShot_20261125_092756914",
    },
    "name"     : {
        "InShot_20261125_092023168.mp4",
        "InShot_20261125_092756914.jpg",
    },
    "hash"     : {"whcxqtk6yv784rjq", "9582h947rffhsfsp"},
    "folder"   : {
        "id"   : "98a5ebg8yy2fb3vm",
        "count": 2,
    },
},

{
    "#url"     : "https://files.fm/u/98a5ebg8yy2fb3vm",
    "#comment" : "image SHA-1",
    "#class"   : filesfm.FilesfmFolderExtractor,
    "#range"   : "2",
    "#sha1_content": "e07022ae892115718cbfab3b6d36fa43cac47e08",

    "name": "InShot_20261125_092756914.jpg",
},

{
    "#url"     : "https://files.fm/u/98a5ebg8yy2fb3vm",
    "#comment" : "video SHA-1",
    "#class"   : filesfm.FilesfmFolderExtractor,
    "#range"   : "1",
    "#sha1_content": "8c14a76f54f48e430940077aa110058f07d7e8ff",

    "name": "InShot_20261125_092023168.mp4",
},

{
    "#url"     : "https://files.fm/u/abcdefgh",
    "#class"   : filesfm.FilesfmFolderExtractor,
},

)
