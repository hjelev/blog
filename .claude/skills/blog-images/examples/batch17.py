import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# fortnite on linux / EAC v2
SLUG = "fortnite-linux-easy-anti-cheat-v2"
# right side: Epic's official Chapter 7 Season 4 key art (from the Epic Games Store content API), cropped, unmodified
import base64
ART = "/tmp/claude-1000/s/773532811312/scratchpad/fn-dl/header-art.jpg"
b64 = base64.b64encode(open(ART, "rb").read()).decode()
m = ['<defs><clipPath id="artclip"><path d="M520 0 H986 a14 14 0 0 1 14 14 V346 a14 14 0 0 1 -14 14 H520 Z"/></clipPath>'
     '<linearGradient id="artfade" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#14161b"/>'
     '<stop offset="0.38" stop-color="#14161b" stop-opacity="0"/></linearGradient>'
     '<linearGradient id="artbot" x1="0" x2="0" y1="0" y2="1"><stop offset="0.62" stop-color="#14161b" stop-opacity="0"/>'
     '<stop offset="1" stop-color="#14161b" stop-opacity="0.85"/></linearGradient></defs>'
     f'<g clip-path="url(#artclip)"><image x="520" y="0" width="480" height="360" preserveAspectRatio="xMidYMid slice" href="data:image/jpeg;base64,{b64}"/>'
     '<rect x="520" y="0" width="480" height="360" fill="url(#artbot)"/>'
     '<rect x="520" y="0" width="480" height="360" fill="url(#artfade)"/></g>']
m += [pill(700, 300, "EAC v2 · Secure Boot · TPM", "green", size=14, h=36)[0]]
header(IMG + "fortnite-linux-header.svg", "Gaming · Linux · Anti-cheat", ["Fortnite runs on", "Linux (beta)"],
       "Easy Anti-Cheat v2 needs a trusted boot chain. Here's how to check your PC.",
       chip="Dec 2, 2026 · via Proton", accent="green", chip_color="yellow", motif=m)

flow(IMG + "fortnite-linux-chain.svg", "The chain EAC v2 checks before Fortnite starts", [
    dict(t="Secure Boot", d="trusted key", state="yellow"),
    dict(t="Signed kernel", d="+ signed modules"),
    dict(t="Locked-down kernel", d="lockdown, IOMMU"),
    dict(t="EAC v2 service", d="eBPF via BPF LSM", state="green"),
    dict(t="Fortnite", d="via Proton", state="green"),
], arrows=[("verifies", "blue", None), ("boots", "blue", None), ("checks", "blue", None), ("runs", "green", None)],
   sub="No kernel driver: every step depends on the one before it",
   note="Break one link (Secure Boot off, a self-signed kernel, kexec allowed) and the game shows an error at launch.")

terminal(IMG + "fortnite-linux-check.svg", [
    ("$", "bash eac-check.sh"),
    ("err", "  FAIL  Secure Boot is off"),
    ("ok", "  PASS  TPM 2.0 present"),
    ("ok", "  PASS  IOMMU on (DMA-FQ)"),
    ("err", "  FAIL  kernel lockdown: [none] (needs integrity)"),
    ("err", "  FAIL  kexec still allowed"),
    ("ok", "  PASS  BPF LSM active"),
    ("ok", "  PASS  no unsigned modules loaded"),
], title="My Ubuntu 26.10 mini PC: not ready yet", sub="Turning on Secure Boot also fixes lockdown. kexec is set at boot.",
   win="user@mini: ~")

compare(IMG + "fortnite-linux-deck.svg",
    dict(kicker="Linux PC", title="Can run the beta", state="green", items=[
        "Secure Boot available in the firmware",
        "TPM 2.0 for measured boot",
        "Kernel signed by Canonical, Fedora, Universal Blue and others",
        "Tested: Ubuntu, Fedora, Bazzite, CachyOS, Omarchy",
    ], foot="Tournaments still excluded"),
    dict(kicker="Steam Deck / Steam Machine", title="Not supported", state="red", items=[
        "Firmware doesn't support the Secure Boot features EAC v2 needs",
        "SteamOS isn't signed with a recognized key",
        "Bazzite won't help: the firmware blocks it",
    ], foot="Epic: \"The ball is in Valve's court.\""),
    title="Why a Linux PC qualifies and a Steam Deck doesn't")

header_md(SLUG, "fortnite-linux-header.svg", "Fortnite runs on Linux in beta through Proton with Easy Anti-Cheat v2, which needs Secure Boot, TPM 2.0 and IOMMU; Steam Deck not supported yet")
