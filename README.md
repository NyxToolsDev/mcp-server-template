# MCP Server Template

A minimal, production-ready boilerplate for building Python MCP servers. Build your first MCP server in 30 minutes.

## What is MCP?

Model Context Protocol (MCP) is how Claude connects to external tools. An MCP server describes "tools" that Claude can call — like checking a calendar, querying a database, or creating an invoice.

Think of it like a USB port for AI. You plug in a server, Claude gains a new ability.

## What's in This Template

```
mcp-server-template/
├── src/
│   └── my_mcp_server/
│       ├── __init__.py        # Package init
│       ├── __main__.py        # Entry point
│       └── server.py          # MCP server with example tools
├── tests/
│   └── test_server.py         # Example tests
├── pyproject.toml              # Package config (ready for PyPI)
├── README.md                   # This file
└── LICENSE                     # MIT
```

## Quick Start

### 1. Clone and rename

```bash
git clone https://github.com/NyxToolsDev/mcp-server-template.git my-mcp-server
cd my-mcp-server
```

### 2. Install dependencies

```bash
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux
pip install -e ".[dev]"
```

### 3. Run the server

```bash
python -m my_mcp_server
```

### 4. Add to Claude Code

Add to your Claude Code MCP config (`~/.claude/mcp_servers.json`):

```json
{
  "my-mcp-server": {
    "command": "python",
    "args": ["-m", "my_mcp_server"],
    "env": {}
  }
}
```

Restart Claude Code. Your tools are now available.

## How to Add Your Own Tools

Open `src/my_mcp_server/server.py`. You'll see an example tool:

```python
@server.tool()
async def hello(name: str) -> str:
    """Say hello to someone."""
    return f"Hello, {name}!"
```

To add a new tool:

1. Write a function with type hints and a docstring
2. Decorate it with `@server.tool()`
3. Claude will automatically discover it

The docstring is critical — it tells Claude when and how to use the tool. Be specific.

### Example: Weather Tool

```python
@server.tool()
async def get_weather(city: str) -> str:
    """Get current weather for a city. Use when the user asks about weather conditions."""
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"https://api.weather.com/{city}")
        data = resp.json()
        return f"{city}: {data['temp']}°F, {data['condition']}"
```

### Example: Database Query Tool

```python
@server.tool()
async def query_users(search: str) -> str:
    """Search for users by name or email. Returns matching user records."""
    results = db.users.find({"$text": {"$search": search}})
    return json.dumps(results, indent=2)
```

## Tips for Good MCP Servers

1. **Tool descriptions matter more than code.** If Claude doesn't understand WHEN to use a tool, perfect implementation is useless.

2. **Return strings, not objects.** MCP tools return text that Claude reads. Format output as readable text or JSON strings.

3. **Handle errors gracefully.** Return error messages as strings — don't let exceptions crash the server.

4. **Keep tools focused.** One tool = one action. Don't make a tool that "does everything."

5. **Test with Claude.** The real test is whether Claude picks the right tool at the right time.

## Publishing to PyPI

When your server is ready:

1. Update `pyproject.toml` with your package name, description, and URLs
2. Build: `python -m build`
3. Upload: `twine upload dist/*`

## Want Production-Ready MCP Servers?

This template gets you started. For production MCP servers with full auth, error handling, premium features, and documentation:

- [Calendly MCP Server](https://github.com/NyxToolsDev/calendly-mcp-server) — Calendar management from Claude
- [QuickBooks MCP Server](https://github.com/NyxToolsDev/quickbooks-mcp-server) — Financial queries in plain English
- [DICOM/HL7 MCP Server](https://github.com/NyxToolsDev/dicom-hl7-mcp-server) — Healthcare interoperability

All open source (MIT). Free core + premium features.

---

**Built by [NyxTools](https://github.com/NyxToolsDev)** · LEW Enterprises LLC
