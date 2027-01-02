"""Tests for network helpers."""

import pytest

from fixit.network import ip_check


def test_ip_check_private_ipv4():
    info = ip_check("192.168.1.1")
    assert info["version"] == "IPv4"
    assert info["kind"] == "private"


def test_ip_check_loopback():
    assert ip_check("127.0.0.1")["kind"] == "loopback"


def test_ip_check_public_ipv6():
    info = ip_check("2001:4860:4860::8888")
    assert info["version"] == "IPv6"
    assert info["kind"] == "public"


def test_ip_check_invalid_raises():
    with pytest.raises(ValueError):
        ip_check("999.999.999.999")
