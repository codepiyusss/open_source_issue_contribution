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
