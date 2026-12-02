# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import telegram


__tests__ = (
{
    "#url"     : "https://t.me/ttttanit",
    "#class"   : telegram.TelegramUserExtractor,
    "#pattern" : r"https://cdn\d+\.telesco\.pe/file/[A-Za-z0-9_-]+\.jpg",
    "#count"   : 1,

    "username" : "ttttanit",
    "extension": "jpg",
},

{
    "#url"     : "https://t.me/s/ttttanit",
    "#class"   : telegram.TelegramUserExtractor,
},

{
    "#url"     : "https://telegram.me/ttttanit",
    "#class"   : telegram.TelegramUserExtractor,
},

{
    "#url"     : "https://t.me/telegram",
    "#class"   : telegram.TelegramUserExtractor,
},

)
