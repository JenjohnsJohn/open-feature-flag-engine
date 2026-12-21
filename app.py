import zlib
import json


def enabled(flag, subject, percent):
    if type(percent) is not int or not 0 <= percent <= 100:
        raise ValueError("invalid percentage")
    key = json.dumps([flag, subject]).encode()
    return zlib.crc32(key) % 100 < percent
