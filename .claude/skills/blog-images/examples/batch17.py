import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# fortnite on linux / EAC v2
SLUG = "fortnite-linux-easy-anti-cheat-v2"
m = [logo("linux", 590, 70, 96)]
m += [link(700, 118, 760, 118)]
m += [box(770, 50, 190, 140, "panel", "green", rx=14, sw=2) + icon("shield-check", 820, 66, 90, accent="green") + T(865, 178, "EAC v2", 17, "green", bold=True, mono=True, anchor="middle")]
m += [box(590, 222, 370, 40, "panel", "line", rx=10) + T(610, 248, "Secure Boot · TPM 2.0 · IOMMU", 16, "text", mono=True)]
m += [box(590, 272, 370, 40, "panel", "line", rx=10) + T(610, 298, "Steam Deck", 16, "text", mono=True) + T(940, 298, "not yet", 16, "red", bold=True, mono=True, anchor="end")]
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
