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
    "c5d8326194861d57d9ac8c84685f71541bd11aaa554a9ce905c8a624df0f8af6")
AES_KEY = bytes.fromhex(
    "6f79c12352ae8a045b0d675c56f84e7e76a087d56fea1e4f8ac1179fc8e1c635")
PREFIX = "2z2"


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
