# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import hentaidad


__tests__ = (
{
    "#url"     : "https://hentaidad.com/kisaki-aria-hentai-136254621",
    "#class"   : hentaidad.HentaidadGalleryExtractor,
    "#pattern" : r"https://hentaidad\.com/content/images/2025/8/kisaki-aria-hentai-136254621-\d+\.webp",
    "#count"   : 98,

    "count"      : 98,
    "num"        : range(1, 98),
    "cover"      : "https://hentaidad.com/content/images/2025/8/kisaki-aria-hentai-136254621-1-thumb.webp",
    "date"       : "dt:2026-04-06 18:41:19",
    "description": "Exclusive Kisaki Aria Hentai by Amane - Uncensored.",
    "extension"  : "webp",
    "filename"   : str,
    "gallery_id" : 136254621,
    "lang"       : "en",
    "slug"       : "kisaki-aria-hentai-136254621",
    "title"      : "Kisaki Aria Hentai by Amane - Uncensored",
    "type"       : "gallery",
},

{
    "#url"     : "https://hentaidad.com/anneli-wiles-sex-hentai-kiyoubinbou",
    "#comment" : "no 'gallery_id'",
    "#class"   : hentaidad.HentaidadGalleryExtractor,
    "#pattern" : r"https://hentaidad\.com/uploads/galleries/anneli-wiles-sex-hentai-kiyoubinbou/img_\w+_\d+\.webp",
    "#count"   : 19,

    "count"      : 19,
    "cover"      : "https://hentaidad.com/uploads/thumbnails/thumb_03ce09a906e32481.webp",
    "date"       : "dt:2026-04-06 07:03:40",
    "description": "kiyoubinbou",
    "extension"  : "webp",
    "filename"   : str,
    "gallery_id" : 0,
    "lang"       : "en",
    "slug"       : "anneli-wiles-sex-hentai-kiyoubinbou",
    "title"      : "Anneli Wiles Sex  Hentai | kiyoubinbou",
    "type"       : "gallery",
},

{
    "#url"     : "https://hentaidad.com/oshi-no-ko-the-dark-side-of-showbiz-part-1-full-animation",
    "#comment" : "video (#757)",
    "#class"   : hentaidad.HentaidadGalleryExtractor,
    "#results" : "https://video.hentaidad.com/videos/e0f77f47c965301b41535116c18a0b8d21b4e2d09f470ca60de852e1d112dd7d.mp4",

    "count"      : 1,
    "cover"      : "https://hentaidad.com/uploads/thumbnails/studio_f829845afa00fdd142e5620b0a504abc_auto.webp",
    "date"       : "dt:2026-12-25 03:54:08",
    "description": "Behind the dazzling lights of the entertainment industry lies a world that isn't always as beautiful as it seems. As Kana struggles with setbacks in her a…",
    "extension"  : "mp4",
    "filename"   : "e0f77f47c965301b41535116c18a0b8d21b4e2d09f470ca60de852e1d112dd7d",
    "gallery_id" : 0,
    "lang"       : "en",
    "num"        : 1,
    "slug"       : "oshi-no-ko-the-dark-side-of-showbiz-part-1-full-animation",
    "title"      : "Oshi no Ko: The Dark Side of Showbiz — Part 1 | Full Animation",
    "type"       : "video",
},

{
    "#url"     : "https://hentaidad.com/search?q=boobs",
    "#class"   : hentaidad.HentaidadSearchExtractor,
    "#pattern" : hentaidad.HentaidadGalleryExtractor.pattern,
    "#count"   : range(65, 200),
},

{
    "#url"     : "https://hentaidad.com/hentai/big-boobs/2",
    "#class"   : hentaidad.HentaidadTagExtractor,
    "#pattern" : hentaidad.HentaidadGalleryExtractor.pattern,
    "#count"   : range(25, 200),
},

)
