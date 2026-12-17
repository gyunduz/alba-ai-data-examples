# Cursor and VS Code

## VS Code (`.vscode/mcp.json`)
```json
{
  "servers": {
    "alba-tender-radar": {
      "type": "http",
      "url": "https://mcp.apify.com?tools=albamediagroup/alba-tender-radar"
    }
  }
}
```
VS Code starts the Apify OAuth sign-in the first time the tool is used.

## Cursor (`~/.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "alba-tender-radar": {
      "url": "https://mcp.apify.com?tools=albamediagroup/alba-tender-radar"
    }
  }
}
```
If your setup needs a token instead of OAuth, add `"headers": { "Authorization": "Bearer <APIFY_TOKEN>" }` and keep the file out of git.
