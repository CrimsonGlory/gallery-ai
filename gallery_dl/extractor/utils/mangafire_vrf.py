# -*- coding: utf-8 -*-

# Copyright 2026 Mike Fährmann
#
# This program is free software; you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 2 as
# published by the Free Software Foundation.

"""VRF generation and API payload decryption for mangafire.to

Tokens are HMAC-SHA256 over ``{base36(unix//600)}\\n{pathname+search}``
with a 16-character URL-safe Base64 prefix. Successful ``x-enc: 1``
bodies are AES-GCM (12-byte IV prefix, 16-byte tag suffix) followed by
raw DEFLATE.
"""

import hmac
import hashlib
import time
import zlib

from ... import aes, util

HMAC_KEY = bytes.fromhex(
    "76fee65af04911d79730a93585b31cc4efd99da4c9b733eedb877e9af6b1cd40")
AES_KEY = bytes.fromhex(
    "80cad9780763df4f94142f95a3e38fc54da265319c7c07e0bef593a553625e75")
PREFIX = "3kz"


def generate(path):
    period = util.b36encode(int(time.time()) // 600)
    digest = hmac.new(
        HMAC_KEY, (period + "\n" + path).encode(), hashlib.sha256).digest()
    token = util.b64encode(digest).replace("+", "-").replace("/", "_")[:16]
    return PREFIX + "." + period + "." + token


def decrypt(data):
    iv, payload = data[:12], data[12:]
    plain = aes.aes_gcm_decrypt_and_verify_bytes(
        payload[:-16], AES_KEY, payload[-16:], iv)
    return zlib.decompress(plain, -15)
