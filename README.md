# AI Ready Web Toolkit

An open-source Agent Skill for building web projects that are discoverable by search and AI, accessible to legitimate agents, and prepared for relevant commerce integrations. Independent project — not affiliated with or certified by OpenAI, Anthropic or Google.

## What it does

- Applies technical SEO, GEO/AEO, accessibility and structured data to appropriate public pages.
- Designs and validates MCP and WebMCP interfaces for meaningful use cases, with privacy and security by default.
- Evaluates merchant feeds, business eligibility, browser-agent access and checkout/Wallet readiness where applicable.
- Produces a weighted readiness report with evidence, coverage, critical gates and deferred items. No guarantee of rankings, sales or platform approval.
- Adapts to landing pages, local services, SaaS, shops, marketplaces and private applications. Works with any stack.

## Install

The same canonical skill lives in `plugins/agentic-web-ready/skills/agentic-web-ready/`. Install one copy, not all variants at once. Review source before installing. No remote MCP servers, lifecycle hooks or external dependencies are bundled; the skill instructs your coding agent to design project-specific integrations.

### ChatGPT web

Where custom skill upload is available (eligible workspaces), open Plugins > Skills > Add > Upload from your computer and select the standalone `agentic-web-ready-skill.zip`. Where plugin upload is available, use `agentic-web-ready-plugin.zip` instead. Availability depends on plan/workspace. On Plus, if Skills is not available, attach `SKILL.md` plus its references or put them in your Project and ask ChatGPT to follow them. This is not global installation.

### Claude web

Customize > Skills > upload the standalone skill ZIP (enable code execution if required). See Anthropic's current custom skills guidance. Use the separate plugin archive only where custom plugin upload is available.

### Codex / Claude Code: project-level install

From a checkout of this repository, copy the entire skill directory into your target repository. Bash example (replace the target path):

```bash
mkdir -p /path/to/project/.agents/skills
cp -R plugins/agentic-web-ready/skills/agentic-web-ready /path/to/project/.agents/skills/
# Claude Code equivalent:
mkdir -p /path/to/project/.claude/skills
cp -R plugins/agentic-web-ready/skills/agentic-web-ready /path/to/project/.claude/skills/
```

For personal installation use `~/.agents/skills/` (Codex) or `~/.claude/skills/` (Claude Code), subject to host support. Explicit invocation: `$agentic-web-ready` in Codex, `/agentic-web-ready` for a standalone Claude Code skill. Natural-language invocation also works when the agent discovers the skill.

### Marketplace installation (after publishing to GitHub)

Replace `YOUR-USERNAME/agentic-web-ready` with the actual repository. Claude Code:

```text
/plugin marketplace add YOUR-USERNAME/agentic-web-ready
/plugin install agentic-web-ready@agentic-web-ready-marketplace
```

Codex CLI:

```bash
codex plugin marketplace add YOUR-USERNAME/agentic-web-ready
```

Then choose the plugin from the marketplace in the ChatGPT desktop/Codex plugin interface when supported. The included marketplace manifests use documented layouts; actual install must be tested in the relevant host. If discovery fails, use standalone skill copy above.

## Make it a project convention

Merge the instructions in `templates/project-instructions.md` (inside the skill) into existing `AGENTS.md` and/or `CLAUDE.md`. Do not overwrite existing project rules. Commit those instructions and optionally the skill itself to the project. Skills can be selected automatically, but repository instructions improve consistency; they are not a guarantee of invocation or an automated enforcement system.

## Example prompts

- "Use Agentic Web Ready to audit this repository. Do not change files. Score every applicable control with evidence."
- "Build this new Next.js site using Agentic Web Ready as a baseline. Prioritize SEO/GEO and propose safe MCP/WebMCP tools. Implement only what fits this project and test it."
- "Review this release with Agentic Web Ready. Fix safe issues within scope; identify critical blockers and do not deploy."
- "Apply Agentic Web Ready to a Brazilian law firm landing page. Do not add a retail catalog or payment flow; check applicable professional advertising rules."

## Local audit and tests

```bash
python plugins/agentic-web-ready/skills/agentic-web-ready/scripts/audit.py /path/to/project
python -m unittest discover -s tests -v
```

Python 3.9+; standard library only. The scanner is read-only and returns file-path hints, not a verified score. Runtime validation requires actual project access, test credentials and eligible platforms. Review outputs before sharing.

## Publish on GitHub

Create a new public repository called `agentic-web-ready`. Unzip the repository bundle, then from its root:

```bash
git init -b main
git add .
git commit -m "Initial release: Agentic Web Ready v0.1.0"
git remote add origin https://github.com/YOUR-USERNAME/agentic-web-ready.git
git push -u origin main
```

Alternatively use GitHub's web upload (ensure hidden directories are preserved; Git is preferred). Create a `v0.1.0` release and attach the standalone skill and plugin ZIPs. Suggested topics: `agent-skills`, `seo`, `geo`, `mcp`, `webmcp`, `agentic-commerce`, `claude-code`, `codex`.

## Limitations

This is a developer workflow and not a merchant integration by itself. It does not expose an MCP endpoint, enable Wallet, enroll merchants, register a business, submit products or guarantee indexation. Those require project-specific implementation and current eligibility. The audit script is intentionally heuristic, not a security scanner. No live host installation or merchant transaction has been tested for this release. The rule weights are an independent prioritization model, not a platform standard.

See `LICENSE`, `CONTRIBUTING.md`, and the skill's `references/sources.md`. Documentation in English for portability; the skill responds in the user's language.
