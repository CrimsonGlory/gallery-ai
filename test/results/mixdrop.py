# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import mixdrop
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://mixdrop.ag/f/k0mmklw8axe09e",
    "#comment" : "file removed",
    "#class"   : mixdrop.MixdropFileExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://mxdrop.click/f/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://m1xdrop.com/e/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://m1xdrop.com/f/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://m1xdrop.net/e/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://m1xdrop.net/f/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://m1xdroop.net/f/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://mxdrop.st/f/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://mixdrop.top/e/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://mixdrop.top/f/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

{
    "#url"     : "https://mixdrop.ag/e/k0mmklw8axe09e",
    "#class"   : mixdrop.MixdropFileExtractor,
},

)
