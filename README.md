# search_mcp
google search mcp server


# setup

## codex

Add following text into `~/.codex/config.toml`

```toml
[mcp_servers.search]
command = "/opt/homebrew/bin/uv"
args = [ "run", "--with", "mcp", "mcp", "run",  "/path/to/main.py"]
env = { "SHELL" = "/bin/zsh", "TERM" = "tmux-256color", "GOOGLE_API_KEY" = "xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx", "GOOGLE_SEARCH_ENGINE_ID" = "xxxxxxxxxxxxxxxxx" }
```

# Test

you can test the MCP server locally with:

```bash
uv run --with mcp mcp dev /path/to/main.py
```

# Environment Variables

- `GOOGLE_API_KEY`: Your Google API key.
- `GOOGLE_SEARCH_ENGINE_ID`: Your custom search engine ID.

Make sure these are set correctly in `~/.codex/config.toml` as shown above.
