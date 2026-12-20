from typing import Optional

import aiohttp

from narudzbe import BASE_URL, NARUDZBE

def kasnjenje(rok, eta):
    r = rok-eta
    if r>=0:
        return 0
    return r

def kasne(rezultati) -> list[tuple[str, int]]:
    return None