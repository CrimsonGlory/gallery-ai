# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import mangafire
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://mangafire.to/title/qzq9j-re-employment-of-the-former-strongest-hero/chapter/9308106",
    "#comment" : "pre-v2 numeric chapter id",
    "#class"   : mangafire.MangafireChapterExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://mangafire.to/title/qzq9j-re-employment-of-the-former-strongest-hero/chapter/q0v04yd",
    "#class"   : mangafire.MangafireChapterExtractor,
    "#pattern" : r"https://\w+\.mfcdn\d\.xyz/mf/\w+/h/p\.jpg",
    "#count"   : 37,

    "chapter"       : 4,
    "chapter_id"    : "q0v04yd",
    "chapter_minor" : "",
    "chapter_string": "4",
    "chapter_type"  : "unofficial",
    "count"         : 37,
    "page"          : range(1, 37),
    "cover"         : r"re:https://(?:static|s)\.mfcdn\.\w+/.+\.(?:jpe?g|webp)",
    "description"   : str,
    "extension"     : "jpg",
    "filename"      : "p",
    "lang"          : "en",
    "manga"         : "Re-Employment of the Former Strongest Hero",
    "manga_id"      : "qzq9j",
    "manga_hid"     : "qzq9j",
    "manga_slug"    : "re-employment-of-the-former-strongest-hero",
    "official"      : False,
    "year"          : 2022,
    "rating"        : {int, float},
    "status"        : "releasing",
    "title"         : "The Former Strongest Hero Makes a Choice",
    "type"          : "manga",
    "author"        : list,
    "manga_titles"  : list,
    "tags"          : list,
    "themes"        : list,

},

{
    "#url"     : "https://mangafire.to/title/6wmv9-munou-wa-fuyou-to-iware-tokei-tsukai-no-boku-wa-shokunin-guild-kara-oidasareru-mo-dungeon-no-shinbu-de-shin-mo-chikara-ni-kakusei-suru/chapter/4765506",
    "#comment" : "pre-v2 numeric chapter id",
    "#class"   : mangafire.MangafireChapterExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://mangafire.to/title/6wmv9-munou-wa-fuyou-to-iware-tokei-tsukai-no-boku-wa-shokunin-guild-kara-oidasareru-mo-dungeon-no-shinbu-de-shin-mo-chikara-ni-kakusei-suru/chapter/q3rw5d",
    "#class"   : mangafire.MangafireChapterExtractor,
    "#pattern" : r"https://\w+\.mfcdn\d\.xyz/mf/\w+/h/p\.jpg",
    "#count"   : 13,

    "chapter"       : 14,
    "chapter_id"    : "q3rw5d",
    "chapter_minor" : ".1",
    "chapter_string": "14.1",
    "count"         : 13,
    "page"          : range(1, 13),
    "cover"         : r"re:https://(?:static|s)\.mfcdn\.\w+/.+\.(?:jpe?g|webp)",
    "description"   : str,
    "extension"     : "jpg",
    "filename"      : "p",
    "lang"          : "en",
    "manga"         : str,
    "manga_id"      : {int, str},
    "manga_slug"    : str,
    "?published"    : str,
    "?publisher"    : list,
    "?score"        : range(5, 10),
    "status"        : str,
    "title"         : "Part 1 - Karim's Purpose",
    "type"          : str,
    "author"        : list,
    "manga_titles"  : list,
    "tags"          : list,
},

{
    "#url"     : "https://mangafire.to/title/6wmv9-munou-wa-fuyou-to-iware-tokei-tsukai-no-boku-wa-shokunin-guild-kara-oidasareru-mo-dungeon-no-shinbu-de-shin-mo-chikara-ni-kakusei-suru/volume/301787",
    "#comment" : "pre-v2 numeric volume id",
    "#class"   : mangafire.MangafireChapterExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://mangafire.to/title/6wmv9-munou-wa-fuyou-to-iware-tokei-tsukai-no-boku-wa-shokunin-guild-kara-oidasareru-mo-dungeon-no-shinbu-de-shin-mo-chikara-ni-kakusei-suru/volume/wzr41",
    "#comment" : "volume",
    "#class"   : mangafire.MangafireChapterExtractor,
    "#pattern" : r"https://\w+\.mfcdn\d\.xyz/mf/\w+/h/p\.jpg",
    "#count"   : range(140, 250),

    "volume"        : 2,
    "volume_id"     : "wzr41",
    "chapter"       : 0,
    "chapter_id"    : "wzr41",
    "chapter_minor" : "",
    "chapter_string": "2",
},

{
    "#url"     : "https://mangafire.to/title/xjj0w-im-a-noble-on-the-brink-of-ruin-so-i-might-as-well-try-mastering-magic",
    "#class"   : mangafire.MangafireMangaExtractor,
    "#pattern" : mangafire.MangafireChapterExtractor.pattern,
    "#count"   : range(40, 200),

    "chapter"       : int,
    "chapter_id"    : {int, str},
    "chapter_minor" : {"", ".1", ".2", ".3", ".5"},
    "chapter_string": str,
    "cover"         : r"re:https://(?:static|s)\.mfcdn\.\w+/.+\.(?:jpe?g|webp)",
    "description"   : str,
    "lang"          : "en",
    "manga"         : str,
    "manga_id"      : {int, str},
    "manga_slug"    : str,
    "?published"    : str,
    "?publisher"    : list,
    "?score"        : {int, float},
    "status"        : str,
    "title"         : str,
    "type"          : str,
    "author"        : list,
    "manga_titles"  : list,
    "tags"          : list,
},

{
    "#url"     : "https://mangafire.to/title/90vp0-the-bastard-of-swordborne",
    "#class"   : mangafire.MangafireMangaExtractor,
    "#pattern" : mangafire.MangafireChapterExtractor.pattern,
    "#count"   : range(70, 250),

    "author"        : list,
    "chapter"       : int,
    "chapter_id"    : {int, str},
    "chapter_minor" : str,
    "chapter_string": str,
    "cover"         : r"re:https://(?:static|s)\.mfcdn\.\w+/.+\.(?:jpe?g|webp)",
    "description"   : str,
    "lang"          : "en",
    "manga"         : str,
    "manga_id"      : {int, str},
    "manga_slug"    : str,
    "?published"    : str,
    "?publisher"    : {list, tuple},
    "?score"        : range(8, 10),
    "status"        : str,
    "title"         : str,
    "type"          : str,
    "manga_titles"  : list,
    "tags"          : list,
},

)
