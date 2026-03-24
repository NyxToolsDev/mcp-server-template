"""Tests for MCP server tools."""

import pytest

from my_mcp_server.server import add_numbers, hello, search_items


@pytest.mark.asyncio
async def test_hello():
    result = await hello("World")
    assert result == "Hello, World!"


@pytest.mark.asyncio
async def test_add_numbers():
    result = await add_numbers(2, 3)
    assert "5" in result


@pytest.mark.asyncio
async def test_search_items():
    result = await search_items("test", max_results=3)
    assert "test" in result
    assert "Found 3 results" in result


@pytest.mark.asyncio
async def test_search_items_default_max():
    result = await search_items("query")
    assert "Found 5 results" in result
