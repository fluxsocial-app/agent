# FluxSocial plugin for ChatGPT and Codex

The package for OpenAI's plugin directory, which serves ChatGPT and Codex from one listing. It
connects to the full FluxSocial MCP server (`https://www.fluxsocial.app/api/mcp`, OAuth with
dynamic client registration), so it includes image and video creation.

| File | What it is |
| --- | --- |
| `plugin.json` | Manifest, directory listing (`extensions.com.openai.interface`) and review test cases |
| `mcp.json` | The remote MCP server and its OAuth mode |
| `skills/fluxsocial/SKILL.md` | The FluxSocial flows and rules, without the REST fallback |
| `assets/` | Listing logo and composer icon (512x512 PNG) |

Build the upload:

```bash
python openai-plugin/build.py
```

It writes `openai-plugin/dist/fluxsocial-openai-plugin.zip`. Raise `version` in `plugin.json`
for every new upload.

Not in the ZIP, entered in the portal's review form instead: the reviewer's test account
(password login, no MFA or email code), its sign-in steps, and the demo video link.
