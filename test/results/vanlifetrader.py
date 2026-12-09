# -*- coding: utf-8 -*-

# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

from gallery_dl.extractor import vanlifetrader
from gallery_dl import exception


__tests__ = (
{
    "#url"     : "https://vanlifetrader.com/listing/untrapped-solutions-new-build-mercedes-sprinter-144-awd-a2738b/",
    "#class"   : vanlifetrader.VanlifetraderListingExtractor,
    "#pattern" : r"https://vanlifetrader\.com/wp\-content/uploads/\d{4}/\d{2}/.+",
    "#count"   : range(1, 100),

    "date"      : "type:datetime",
    "extension" : str,
    "filename"  : str,
    "listing_id": 416977,
    "media_id"  : int,
    "num"       : range(1, 100),
    "slug"      : "untrapped-solutions-new-build-mercedes-sprinter-144-awd-a2738b",
    "title"     : "Untrapped Solutions New Build: Mercedes Sprinter 144 AWD",
},

{
    "#url"     : "https://vanlifetrader.com/listing/2026-geotrek-flatiron-ascent-mercedes-sprinter-144-awd-89fec0/",
    "#comment" : "listing removed",
    "#class"   : vanlifetrader.VanlifetraderListingExtractor,
    "#exception": exception.NotFoundError,
},

{
    "#url"     : "https://vanlifetrader.com/listing/2025-nomad-euphoria-xl-queen-bed-awd-3500-sprinter-chassis-4cf88d/",
    "#class"   : vanlifetrader.VanlifetraderListingExtractor,
    "#pattern" : r"https://vanlifetrader\.com/wp\-content/uploads/\d{4}/\d{2}/.+",
    "#count"   : range(1, 100),

    "date"      : "type:datetime",
    "extension" : str,
    "filename"  : str,
    "listing_id": 525436,
    "media_id"  : int,
    "num"       : range(1, 100),
    "slug"      : "2025-nomad-euphoria-xl-queen-bed-awd-3500-sprinter-chassis-4cf88d",
    "title"     : "2025 Nomad Euphoria XL Queen Bed (AWD 3500 Sprinter Chassis)",
},

{
    "#url"     : "https://vanlifetrader.com/explore/",
    "#class"   : vanlifetrader.VanlifetraderExploreExtractor,
    "#pattern" : vanlifetrader.VanlifetraderListingExtractor.pattern,
    "#count"   : ">= 1",
},

)
