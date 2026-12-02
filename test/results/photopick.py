# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import photopick


__tests__ = (
{
    "#url"     : "https://www.photo-pick.com/online/EAoFB9sU.link",
    "#class"   : photopick.PhotopickAlbumExtractor,
    "#results" : (
        "https://www.photo-pick.com/online/api/v1/albums/d57685c5-1672-48c1-8a38-35ab1772a483.jpg",
        "https://www.photo-pick.com/online/api/v1/albums/6bdcc0aa-434f-4666-b12b-972a293d6de2.jpg",
        "https://www.photo-pick.com/online/api/v1/albums/64d1cddd-4dc5-41e4-9b97-bb6f484bed6f.jpg",
        "https://www.photo-pick.com/online/api/v1/albums/8c2f663c-f944-455b-9462-7fa1dffea59e.jpg",
    ),

    "album_id"   : "c63f6fc1-9ac4-42ca-a15b-5a126d69fe5d",
    "album_title": "Album de fotos",
    "link_id"    : "EAoFB9sU",
    "count"      : 4,
    "extension"  : "jpg",
    "filename"   : {"IMG_3862", "IMG_3868", "IMG_3866", "IMG_3860"},
    "id"         : {
        "d57685c5-1672-48c1-8a38-35ab1772a483",
        "6bdcc0aa-434f-4666-b12b-972a293d6de2",
        "64d1cddd-4dc5-41e4-9b97-bb6f484bed6f",
        "8c2f663c-f944-455b-9462-7fa1dffea59e",
    },
},

{
    "#url"     : "https://www.photo-pick.com/online/AbCdEfGh.link",
    "#class"   : photopick.PhotopickAlbumExtractor,
},

)
