"""Network helpers for the fixit CLI."""

import ipaddress
from typing import Dict, Union


def subnet_info(cidr: str) -> Dict[str, Union[str, int]]:
    """Return details of a network in CIDR notation.

    Raises ValueError for invalid input.
    """
    try:
        network = ipaddress.ip_network(cidr, strict=False)
    except ValueError as exc:
        raise ValueError(f"invalid CIDR network: {cidr}") from exc
    if network.num_addresses > 2:
        usable = network.num_addresses - 2
    else:
        usable = network.num_addresses
    return {
        "network": str(network.network_address),
        "netmask": str(network.netmask),
        "broadcast": str(network.broadcast_address),
        "usable_hosts": usable,
    }
