"""Network helpers for the fixit CLI."""

import ipaddress
from typing import Dict, Union


def ip_check(address: str) -> Dict[str, Union[str, bool]]:
    """Validate an IP address and describe it.

    Raises ValueError for invalid addresses.
    """
    try:
        ip = ipaddress.ip_address(address)
    except ValueError as exc:
        raise ValueError(f"invalid IP address: {address}") from exc
    if ip.is_loopback:
        kind = "loopback"
    elif ip.is_private:
        kind = "private"
    else:
        kind = "public"
    return {
        "version": f"IPv{ip.version}",
        "kind": kind,
        "is_private": ip.is_private,
        "is_loopback": ip.is_loopback,
    }
