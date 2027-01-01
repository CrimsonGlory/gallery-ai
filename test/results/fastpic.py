# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import imagehosts


__tests__ = (
{
    "#url"     : "https://fastpic.org/view/1/2009/1003/0c3dfd079063b645fd6afb29d2df9b7b.jpeg.html",
    "#category": ("imagehost", "fastpic", "image"),
    "#class"   : imagehosts.FastpicImageExtractor,
    "#pattern" : r"https://i1.fastpic.org/big/2009/1003/7b/0c3dfd079063b645fd6afb29d2df9b7b.jpeg\?md5=[^&#]+&expires=\d+",

    "extension": "jpeg",
    "filename" : "0c3dfd079063b645fd6afb29d2df9b7b",
    "post_url" : "https://fastpic.org/view/1/2009/1003/0c3dfd079063b645fd6afb29d2df9b7b.jpeg.html",
    "token"    : "0c3dfd079063b645fd6afb29d2df9b7b",
},

{
    "#url"     : "https://fastpic.org/fullview/124/2024/0923/_54a6a6752cdc59cd945c833e4f655701.jpg.html",
    "#comment" : "'/fullview/' URL",
    "#category": ("imagehost", "fastpic", "image"),
    "#class"   : imagehosts.FastpicImageExtractor,
    "#results" : "https://i124.fastpic.org/big/2024/0923/01/_54a6a6752cdc59cd945c833e4f655701.jpg?md5=08Dvjw2d4aNVCMK8zV_7NQ&expires=1798804800",

    "extension": "jpg",
    "filename" : "_54a6a6752cdc59cd945c833e4f655701",
    "post_url" : "https://fastpic.org/view/124/2024/0923/_54a6a6752cdc59cd945c833e4f655701.jpg.html",
    "token"    : "_54a6a6752cdc59cd945c833e4f655701",
},

{
    "#url"     : "https://i124.fastpic.org/big/2024/0923/01/_54a6a6752cdc59cd945c833e4f655701.jpg",
    "#comment" : "direct link (gh#9983)",
    "#category": ("imagehost", "fastpic", "image"),
    "#class"   : imagehosts.FastpicImageExtractor,
    "#results" : "https://i124.fastpic.org/big/2024/0923/01/_54a6a6752cdc59cd945c833e4f655701.jpg?md5=08Dvjw2d4aNVCMK8zV_7NQ&expires=1798804800",

    "extension": "jpg",
    "filename" : "_54a6a6752cdc59cd945c833e4f655701",
    "post_url" : "https://fastpic.org/view/124/2024/0923/_54a6a6752cdc59cd945c833e4f655701.jpg",
    "token"    : "_54a6a6752cdc59cd945c833e4f655701",
},

{
    "#url"     : "https://i124.fastpic.org/big/2024/0923/01/_54a6a6752cdc59cd945c833e4f655701.jpg?md5=08Dvjw2d4aNVCMK8zV_7NQ&expires=1798804800",
    "#comment" : "trailing query parameters",
    "#category": ("imagehost", "fastpic", "image"),
    "#class"   : imagehosts.FastpicImageExtractor,
    "#pattern" : r"https://i124.fastpic.org/big/2024/0923/01/_54a6a6752cdc59cd945c833e4f655701.jpg\?md5=08Dvjw2d4aNVCMK8zV_7NQ",

    "extension": "jpg",
    "filename" : "_54a6a6752cdc59cd945c833e4f655701",
    "post_url" : "https://fastpic.org/view/124/2024/0923/_54a6a6752cdc59cd945c833e4f655701.jpg",
    "token"    : "_54a6a6752cdc59cd945c833e4f655701",
},

)
