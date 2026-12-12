# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import asurascans

__tests__ = (
{
    "#url"         : "https://asurascans.com/comics/eat-before-you-go-c3ec229b/chapter/86",
    "#category"    : ("", "asurascans", "chapter"),
    "#class"       : asurascans.AsurascansChapterExtractor,
    "#pattern"     : r"https://cdn\.asurascans\.com/asura-images/chapters/eat-before-you-go/86/[0-9a-f]+\.webp(\?v=\d+)?$",
    "#count"       : 27,


    "chapter"      : 86,
    "chapter_id"   : 271768,
    "chapter_minor": "",
    "date"         : "dt:2026-12-10 19:21:03",
    "is_locked"    : False,
    "is_premium"   : False,
    "lang"         : "en",
    "language"     : "English",
    "manga"        : "Eat Before You Go",
    "manga_id"     : 6176,
    "title"        : ""
},

{
    "#url"         : "https://asurascans.com/comics/reincarnation-of-the-suicidal-battle-god-c3ec229b/chapter/101.5",
    "#comment"     : "chapter with .5 and a title",
    "#category"    : ("", "asurascans", "chapter"),
    "#class"       : asurascans.AsurascansChapterExtractor,
    "#pattern"     : r"https://cdn\.asurascans\.com/asura-images/chapters/reincarnation-of-the-suicidal-battle-god/102/[0-9a-f]+\.webp(\?v=\d+)?$",
    "#count"       : 2,


    "chapter"      : 101,
    "chapter_id"   : 269880,
    "chapter_minor": ".5",
    "date"         : "dt:2026-11-24 17:08:44",
    "is_locked"    : False,
    "is_premium"   : False,
    "lang"         : "en",
    "language"     : "English",
    "manga"        : "Reincarnation of the Suicidal Battle God",
    "manga_id"     : 1932,
    "title"        : "{Return Date and Author Note}"
},

{
    "#url"     : "https://asurascans.com/comics/eat-before-you-go-c3ec229b",
    "#category": ("", "asurascans", "manga"),
    "#class"   : asurascans.AsurascansMangaExtractor,
    "#pattern" : asurascans.AsurascansChapterExtractor.pattern,
    "#count"   : 86,

    "lang"     : "en",
    "language" : "English",
    "manga"    : "Eat Before You Go",
    "genres"   : ["Action", "Adventure", "Comedy", "Fantasy", "Slice of Life"],
},

{
    "#url"     : "https://www.asurascans.com/comics/eat-before-you-go-c3ec229b/",
    "#comment" : "www subdomain and trailing slash",
    "#category": ("", "asurascans", "manga"),
    "#class"   : asurascans.AsurascansMangaExtractor,
}
)
