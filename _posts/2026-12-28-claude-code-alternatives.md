---
title: "Best Claude Code Alternatives: 8 Terminal Coding Agents Compared"
seo_title: "8 Best Claude Code Alternatives (Free and Paid)"
description: "Claude Code alternatives compared by price, models and license: Codex CLI, OpenCode, Pi, Antigravity CLI, Copilot CLI, Crush, goose and Mistral Vibe."
date: 2026-12-28
categories: [ai, cli, linux, macos]
image: /static/img/og/claude-code-alternatives-header.png
thumbnail: /static/img/claude-code-alternatives-header.svg
card: /static/img/cards/claude-code-alternatives.webp
---

![Claude Code alternatives: a terminal listing codex, opencode, pi, agy, copilot, crush, goose and vibe](/static/img/claude-code-alternatives-header.svg){: width="1000" height="360"}

The closest replacement for Claude Code is **Codex CLI**, if you're happy to move to another company's models and subscription. If you'd rather not depend on one company again, use **OpenCode**. To try something without paying, start with **Antigravity CLI** or **Copilot CLI**, which both have a free plan.

![Two overlapping terminal windows: Codex CLI's sign-in screen behind, and OpenCode's start screen with its logo in front](/static/img/photos/claude-code-alternatives-agents.webp){: width="1600" height="900" loading="lazy"}
*Codex CLI 0.180.0 and OpenCode 2.6.7 on first start.*

## The short version

| Agent | Made by | License | Models | Cheapest way in |
|---|---|---|---|---|
| [Codex CLI](#codex-cli) | OpenAI | Apache-2.0 | GPT, or local with `--oss` | ChatGPT Plus, $20/month |
| [OpenCode](#opencode) | Anomaly | MIT | almost any | free, bring a key or a local model |
| [Pi](#pi) | Earendil | MIT | almost any | free, bring a key or a local model |
| [Antigravity CLI](#antigravity-cli) | Google | proprietary | Gemini, plus Claude on paid plans | free plan |
| [Copilot CLI](#copilot-cli) | GitHub | proprietary | several companies, or your own | free plan |
| [Crush](#crush) | Charm | FSL-1.1-MIT (source-available) | almost any | free, bring a key or a local model |
| [goose](#goose) | Agentic AI Foundation | Apache-2.0 | almost any | free, bring a key or a local model |
| [Mistral Vibe](#mistral-vibe) | Mistral | Apache-2.0 | Mistral, or your own provider | free plan with limited sessions |

For comparison, Claude Code needs a Claude Pro plan ($20 a month, or $17 billed yearly) or an API account.

## Why people are looking right now

Anthropic released Opus 5.6 and Sonnet 5.6 this month with stricter safeguards around biology, cybersecurity, cryptography and LLM pretraining. Some requests in those areas are redirected to an older model. [Anthropic's announcement](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) calls the safeguards conservative, says they might block valuable work, and says it plans to narrow them.

Developers have been [reporting false positives](https://github.com/anthropics/claude-code/issues/121037), and a Hacker News thread asking [where people moved to from Claude Code](https://news.ycombinator.com/item?id=51002896) passed 500 comments. When I searched it, 70 comments mentioned OpenCode, 61 Codex, 59 Pi and 33 Antigravity. That counts mentions, not votes, but it's a fair hint at what people are trying.

Price and not wanting to be tied to one company come up a lot too. If none of this affects you, [you may not need to switch](#should-you-switch-at-all).

## First decide: one company or any model?

![A one-company agent such as Codex or Antigravity has a flat monthly price and little setup, while an any-model agent such as OpenCode or Pi lets you swap models but leaves the choice and the bill to you](/static/img/claude-code-alternatives-choice.svg){: width="1000" height="418"}

Claude Code comes from the company that makes its models. Codex, Antigravity and Vibe work the same way: sign in, pay monthly and start.

OpenCode, Pi, Crush and goose are only the agent, and you choose the model. That protects you the next time a model changes, but an API key bills you per token, so set a spending limit with the provider first.

## Agents from a model company

### Codex CLI

[Codex CLI](https://github.com/openai/codex) feels most like Claude Code: one command, one subscription, and the same account in the terminal, your editor and the cloud.

Check the plan before you sign up. Many articles say the CLI comes with free ChatGPT, but [OpenAI's pricing page](https://learn.chatgpt.com/docs/pricing) lists only the desktop app under Free and Go ($8). The CLI first appears under **Plus at $20**. Pro starts at $100. The sign-in screen says the same:

![Codex CLI's first screen: sign in with ChatGPT, with usage included in Plus, Pro, Business and Enterprise plans, use a device code, or sign in another way](/static/img/photos/shot-codex-start.webp){: width="1600" height="660" loading="lazy"}
*Codex CLI 0.180.0 on first start.*

It can also use a model on your own machine through Ollama or LM Studio, with `codex --oss`.

```bash
curl -fsSL https://chatgpt.com/codex/install.sh | sh
# or
npm install -g @openai/codex
```

### Antigravity CLI

[Antigravity CLI](https://antigravity.google/product/antigravity-cli), or `agy`, is Google's agent. The [free plan](https://antigravity.google/pricing) includes the Gemini Helium and Hydrogen models with a quota that resets every week. Google AI Pro ($19.99 a month) adds the stronger Neon and Carbon models, and lists Claude Sonnet 5.5 and Opus 5.5 as well.

```bash
curl -fsSL https://antigravity.google/cli/install.sh | bash
```

**Don't start with Gemini CLI.** Plenty of lists still recommend it as the free option, but free and Google AI accounts [moved to Antigravity CLI](https://github.com/google-gemini/gemini-cli) on June 18, 2026. It's now meant for companies with Gemini Code Assist licenses.

### Mistral Vibe

[Mistral Vibe](https://github.com/mistralai/mistral-vibe) is a small open-source agent from the French company Mistral. The free plan has limited coding sessions, and [Pro costs $14.99 a month](https://mistral.ai/pricing) before tax. You can add other providers in its config file.

```bash
curl -LsSf https://mistral.ai/vibe/install.sh | bash
```

## Agents that work with any model

### OpenCode

[OpenCode](https://opencode.ai/) is the most complete of the open-source agents. It has a read-only plan mode, subagents, language server support and a desktop app in beta. You can sign in with a ChatGPT Plus or Pro plan or GitHub Copilot, paste an API key, or use Ollama.

If you want one cheap bill, [OpenCode Go](https://opencode.ai/docs/go/) costs $10 a month and covers a set of open coding models.

I compared it feature by feature in [OpenCode vs Claude Code]({% post_url 2026-10-21-opencode-vs-claude-code %}).

```bash
curl -fsSL https://opencode.ai/v2/install | bash
# or
npm i -g @opencode/cli@latest
```

### Pi

[Pi](https://pi.dev/) takes the opposite approach. It's deliberately small, with no subagents or plan mode, and you add what you need through extensions and packages. It [accepts many plans](https://pi.dev/docs/latest/subscriptions) you may already pay for, including ChatGPT, GitHub Copilot, Google AI Ultra and Kimi Code.

**Know this before you run it:** Pi has [no built-in permission system](https://github.com/earendil-works/pi#permissions--containerization). It can do anything your user account can do, without asking. Run it in a container or a virtual machine if the project or the computer matters.

```bash
curl -fsSL https://pi.dev/install.sh | sh
```

### Copilot CLI

[Copilot CLI](https://github.com/github/copilot-cli) makes sense if your work already lives on GitHub, because it can read your issues and pull requests from the start. [Every Copilot plan](https://docs.github.com/en/copilot/get-started/plans) includes it, even the free one, though Free picks the model for you.

Pro is $10 a month. Agent work uses up monthly credits, and long sessions with a top model use them faster. Opus models start with Pro+ at $39. You can also [connect your own provider](https://docs.github.com/en/copilot/concepts/agents/about-copilot-cli), including Ollama.

```bash
curl -fsSL https://gh.io/copilot-install | bash
# or
npm install -g @github/copilot
```

### Crush

[Crush](https://github.com/charmbracelet/crush) is from Charm, the team behind many good-looking terminal tools. You can change models in the middle of a session and keep the context. It also runs in more places than most, including FreeBSD, OpenBSD and Android.

```bash
brew install charmbracelet/tap/crush
# or
npm install -g @charmland/crush
```

### goose

[goose](https://github.com/aaif-goose/goose) started at Block and now belongs to the Agentic AI Foundation, part of the Linux Foundation. It's a general agent rather than a coding specialist, so it also suits research and automation. It can load local models by itself, without Ollama.

```bash
curl -fsSL https://github.com/aaif-goose/goose/releases/download/stable/download_cli.sh | bash
```

## What about Aider?

[Aider](https://github.com/Aider-AI/aider) is on most lists like this one, and it still works. But its latest GitHub release is from August 2025 and the last code change is from May 2026, so I wouldn't move to it now.

## Moving your project over

Most of your setup is one file. Claude Code reads `CLAUDE.md`, while most other agents look for `AGENTS.md`:

| Agent | Reads `AGENTS.md` | Reads `CLAUDE.md` |
|---|---|---|
| Codex CLI | yes | only if you add it as a fallback name |
| OpenCode | yes | yes, when there's no `AGENTS.md` |
| Pi | yes | yes |
| Copilot CLI | yes | yes |
| Antigravity CLI | yes | not listed in its docs |
| Mistral Vibe | yes | not listed in its docs |

Claude Code [can read `AGENTS.md` too](https://code.claude.com/docs/en/memory), so renaming the file lets you use both during the move:

```bash
git mv CLAUDE.md AGENTS.md
```

MCP servers usually work elsewhere, but you'll have to add them again in the new tool's format. Expect to redo hooks, permissions and plugins by hand.

Try the new agent on a separate git branch for a few days before you cancel anything. Give both the same real task, then compare the changes, the time and the cost.

## Can you keep Claude but drop Claude Code?

Yes, in a few ways:

- **Use an API key** in OpenCode, Crush or goose. You pay per token, which can cost more than a subscription if you use it heavily.
- **Use another plan that includes Claude**, such as Copilot Pro+ or Google AI Pro.
- **Use your Claude plan through OpenCode.** Its [Claude Agent option](https://opencode.ai/docs/providers/) runs Claude Code in the background, so you still need it installed.

What you can't count on is signing in to any other tool with your Claude plan. [Anthropic doesn't permit](https://code.claude.com/docs/en/legal-and-compliance) third-party developers to offer that login in their own apps.

Changing the tool may not change the refusals either, since some of the safeguards belong to the model.

## Should you switch at all?

Stay with Claude Code if it does your work without getting in the way. It has hooks, scheduled tasks, web and phone access, and a lot of integrations, and rebuilding that setup takes time.

It's still worth having a second agent installed. If a model changes, a service goes down or you hit a limit, you can carry on working.

## Which one should you pick?

![Pick Codex CLI for the closest swap, OpenCode for any model, Antigravity CLI for a free start, Pi to build your own, Copilot CLI for GitHub work, and goose for local models](/static/img/claude-code-alternatives-pick.svg){: width="1000" height="394"}

- **You want the closest swap:** Codex CLI with ChatGPT Plus.
- **You want to change models freely:** OpenCode.
- **You don't want to pay yet:** Antigravity CLI, or Copilot CLI if you use GitHub.
- **You like small tools you can shape:** Pi, in a container.
- **You want everything on your own machine:** goose or OpenCode with a local model.
- **You want a European company:** Mistral Vibe.

New to working this way? Read [vibe coding vs spec-driven development]({% post_url 2026-10-21-vibe-coding-vs-spec-driven-development %}) next, or see [how AI agents can help run a homelab]({% post_url 2026-11-28-ai-made-self-hosting-fun-again %}).

*Prices, plans, licenses and install commands checked on December 28, 2026 against each project's own pages. I installed and started Codex CLI and OpenCode for the screenshots. This isn't a benchmark: I haven't compared how well the agents write code.*
