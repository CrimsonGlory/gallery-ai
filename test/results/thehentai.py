# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import thehentai


__tests__ = (
{
    "#url"     : "https://en.thehentai.net/crash-by-spoogiehowl/",
    "#class"   : thehentai.ThehentaiGalleryExtractor,
    "#pattern" : r"https://en\.thehentai\.net/uploads/img/202\d/\d{2}/crash\-by\-spoogiehowl\-porn\-comics?\-english\-\d+\.jpg",
    "#count"   : 220,

    "artist"      : "Spoogiehowl",
    "categories"  : ["Porn Comics"],
    "characters"  : [],
    "count"       : 220,
    "cover"       : "https://en.thehentai.net/uploads/img/2025/01/crash-by-spoogiehowl-porn-comic-english-01.jpg",
    "date"        : "dt:2025-01-30 00:00:00",
    "date_updated": "dt:2026-12-21 00:00:00",
    "extension"   : "jpg",
    "group"       : "",
    "lang"        : "en",
    "num"         : range(1, 220),
    "parody"      : [],
    "series"      : "",
    "slug"        : "crash-by-spoogiehowl",
    "title"       : "Crash",
    "views"       : range(400_000, 2_000_000),
    "tags"        : [
        "Aliens",
        "Big Tits",
        "DickGirl",
        "Furry",
        "Futanari",
        "Latex",
        "Shemale",
        "Small Shorts",
    ],
},

{
    "#url"     : "https://thehentai.net/minha-mae-a-estrela-do-reality-show/",
    "#class"   : thehentai.ThehentaiGalleryExtractor,
    "#pattern" : r"https://thehentai\.net/uploads/img/2021/05/My\-Mom\-The\-Reality\-TV\-Star\-Hentai\-pt\-br\-\d+\.jpg",
    "#count"   : 22,

    "artist"      : "LAZ",
    "characters"  : [],
    "count"       : 22,
    "cover"       : "https://thehentai.net/uploads/img/2021/05/My-Mom-The-Reality-TV-Star-Hentai-pt-br-01.jpg",
    "date"        : "dt:2021-05-10 00:00:00",
    "date_updated": "dt:2021-05-19 00:00:00",
    "extension"   : "jpg",
    "group"       : "JABComix",
    "lang"        : "pt",
    "num"         : range(1, 22),
    "parody"      : [],
    "series"      : "My Mom",
    "slug"        : "minha-mae-a-estrela-do-reality-show",
    "title"       : "Minha Mãe: A Estrela Da TV Da Realidade! 3",
    "views"       : range(1_200_000, 3_000_000),
    "categories"  : [
        "Exclusivo",
        "Hentai HQ",
    ],
    "tags"        : [
        "69",
        "Boquete",
        "Bunda Grande",
        "Coroa",
        "Espanhola",
        "Grupal",
        "Incesto Comic",
        "Mãe",
        "Peitões",
        "Shortinho",
    ],
},

{
    "#url"     : "https://www.thehentai.net/high-roller-audit/",
    "#class"   : thehentai.ThehentaiGalleryExtractor,
},

{
    "#url"     : "https://en.thehentai.net/tag/artist:hottiechats/",
    "#class"   : thehentai.ThehentaiTagExtractor,
    "#results" : (
        "https://en.thehentai.net/night-watc-2/",
        "https://en.thehentai.net/night-watch-by-hottiechats/",
    ),
},

{
    "#url"     : "https://thehentai.net/tag/parodia:honkai-star-rail/",
    "#class"   : thehentai.ThehentaiTagExtractor,
    "#pattern" : thehentai.ThehentaiGalleryExtractor.pattern,
    "#count"   : 49,
},

)
