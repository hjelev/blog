import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# Claude Code alternatives (2026-12-28)
P = IMG + "claude-code-alternatives-"
m = [box(590, 62, 370, 236, "panel", "line", rx=14)]
m += [T(614, 98, "$ which agent", 15, "muted", mono=True)]
names = ["codex", "opencode", "pi", "agy", "copilot", "crush", "goose", "vibe"]
for i, n in enumerate(names):
    x, y = 614 + (i // 4) * 170, 140 + (i % 4) * 38
    if i == 1:
        m += [box(x - 10, y - 23, 156, 34, "#262a33", "blue", rx=6)]
    m += [T(x, y, ">", 17, "blue", bold=True, mono=True), T(x + 22, y, n, 17, "text", bold=(i == 1), mono=True)]
header(P + "header.svg", "AI · terminal", ["Claude Code", "alternatives"],
       "Eight agents by price, models and license", chip="AGENTS.md", accent="blue", motif=m)
compare(P + "choice.svg",
    dict(kicker="Codex, Antigravity, Vibe", title="One company", state="blue", mark="•",
         items=["Sign in and start working", "A flat monthly price", "You depend on its models and rules"],
         foot="Closest to how Claude Code works"),
    dict(kicker="OpenCode, Pi, Crush, goose", title="Any model", state="green", mark="•",
         items=["Swap models when you like", "Can run on your own machine", "API keys are billed per token"],
         foot="Set a spending limit first"),
    title="Two kinds of coding agent")
cards(P + "pick.svg", [
    dict(name="Codex CLI", logo="openai", logo_color="text", desc="The closest swap, with ChatGPT Plus"),
    dict(name="OpenCode", icon="code", desc="Change models whenever you want"),
    dict(name="Antigravity CLI", icon="terminal", desc="A free plan with a weekly quota"),
    dict(name="Pi", icon="package", desc="Small, and you add what you need"),
    dict(name="Copilot CLI", logo="github", desc="Your issues and pull requests at hand"),
    dict(name="goose", icon="desktop", desc="Loads local models by itself"),
], title="Pick by what you need")
