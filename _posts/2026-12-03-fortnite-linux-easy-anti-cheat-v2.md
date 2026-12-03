---
title: "Fortnite Now Runs on Linux (Beta): What Easy Anti-Cheat v2 Needs and Why the Steam Deck Is Left Out"
date: 2026-12-03
categories: [gaming, linux]
description: "Epic's Fortnite beta for Linux runs through Proton with Easy Anti-Cheat v2. What it requires (Secure Boot, TPM 2.0, IOMMU, kernel lockdown), a script to check your PC, which distros work, and why the Steam Deck and Steam Machine can't play."
seo_title: "Fortnite on Linux: Easy Anti-Cheat v2 Requirements and Check Script"
image: /static/img/og/fortnite-linux-header.png
thumbnail: /static/img/fortnite-linux-header.svg
---

![Fortnite runs on Linux in beta through Proton with Easy Anti-Cheat v2, which needs Secure Boot, TPM 2.0 and IOMMU; Steam Deck not supported yet](/static/img/fortnite-linux-header.svg){: width="1000" height="360"}

On 2 December Epic announced that **Fortnite now runs on Linux in beta**. In Epic's words: "Starting today, the Windows version of Fortnite is available on Linux through the Proton compatibility layer." For years Epic said no to Linux, mainly because its anti-cheat couldn't trust the system the game was running on.

The change that makes it possible is **Easy Anti-Cheat Linux v2** (EAC v2). It doesn't install a kernel driver. Instead it checks that your PC booted through a chain it can verify, and then uses eBPF to keep other processes away from the game. That makes it much harder to cheat, but it also means many Linux PCs won't qualify out of the box. The **Steam Deck and Steam Machine can't run it at all**.

![Fortnite Battle Royale key art for the current season: a player hunched over a glowing PC in a dark room full of monitors](/static/img/fortnite-linux/keyart.webp){: width="1600" height="900"}
*Fortnite Battle Royale key art. Image: Epic Games.*

This post covers what EAC v2 checks, a short script that tells you whether your PC passes, which distros work, why SteamOS is left out, and what it could mean for other games.

> **TL;DR**
> - **Fortnite on Linux is a beta.** It's the Windows build running through Proton. You install it with the Epic Games Launcher, which now has a Linux preview build.
> - **Requirements:** Secure Boot with keys Epic recognizes, TPM 2.0, IOMMU on (not in passthrough mode), kernel lockdown in integrity mode, kexec disabled, the BPF LSM active, and only signed kernel modules.
> - **Tested distros:** Ubuntu (26.04 LTS and newer), Fedora, Bazzite, CachyOS and Omarchy.
> - **Not supported:** Steam Deck, Steam Machine and tournaments. Epic says Valve needs to support Secure Boot and sign SteamOS: "The ball is in Valve's court."
> - **Nvidia users:** the proprietary driver must be signed with a key Epic recognizes. Modules you build and sign yourself (DKMS/akmods) may not pass.
> - **Next:** Epic plans to let other developers use EAC v2 once Fortnite has tested it in the real world.

## What Epic shipped on 2 December

Epic first described EAC Linux v2 in October without a release date. It said Fortnite would arrive once enough distro maintainers had got their systems ready. On 2 December the beta went live:

- **Fortnite for Windows runs through Proton.** It isn't a native Linux build. The Epic Games Launcher's Linux preview installs EAC v2 and downloads a Proton runtime the first time it runs. GamingOnLinux reports that it used GE-Proton on Fedora KDE.
- **The anti-cheat is new.** Some games have used the old Linux EAC since 2021, but Epic never enabled it for Fortnite. v2 adds checks on how the system booted.
- **Distro maintainers helped.** Epic tested on Ubuntu, Fedora, Bazzite, CachyOS and Omarchy, and thanks Nobara's maintainers for feedback. Other distros can work if they meet the requirements.
- **Tournaments aren't included.** Epic says competitive events have "special integrity requirements that are not yet supported" on Linux.

## How EAC v2 works without a kernel driver

On Windows, Easy Anti-Cheat loads a kernel driver. On Linux, Epic chose not to. According to Epic, "EAC Linux v2 does not install or load an anti-cheat kernel module". Instead it relies on three things:

1. **A boot chain it can trust.** Secure Boot plus TPM 2.0 measured boot show that the firmware, bootloader and kernel are the ones your distro signed, and that nobody swapped them for a modified kernel.
2. **A locked-down kernel.** Lockdown in integrity mode stops even root from changing the running kernel's code. That covers writing to `/dev/mem`, loading unsigned modules, and using kexec to boot a different kernel. With IOMMU enabled, a PCIe or Thunderbolt device can't read the game's memory over DMA either.
3. **eBPF rules while the game runs.** A systemd service starts with the game and stops when it closes. It loads eBPF programs through the BPF LSM (Linux Security Module) that block other processes from reading or writing Fortnite's memory.

![Flow: UEFI Secure Boot verifies the signed bootloader and kernel, the TPM measures each step, the kernel runs with lockdown, IOMMU and the BPF LSM, and the EAC service checks all of it before Fortnite starts](/static/img/fortnite-linux-chain.svg){: width="1000" height="295"}

Each step relies on the one before it. If the kernel could be modified, a locked-down kernel would prove nothing, and the eBPF rules would be easy to remove. So the whole chain has to start at Secure Boot. It's the same reasoning as the signed-eBPF approach in [Shirudo](/shirudo-ebpf-shields-openai-cisco/), but here it protects a game instead of patching an exploit.

There is one upside compared with Windows: nothing stays running in your kernel once you close the game. EAC v2 does need you to use your distro's signed kernel with lockdown on, though, and some people will never accept that on their main PC.

## The full requirements

Here's the list as reported from Epic's requirements page. Not every distro enables all of these by default:

| Requirement | What it means | Usually on by default? |
|---|---|---|
| UEFI Secure Boot | Firmware only boots signed bootloaders | Often off, especially on self-built PCs |
| "A key we recognize" | Your kernel is signed by a distro Epic trusts, not your own key | Yes, if you use the stock distro kernel |
| TPM 2.0 + measured boot | Each boot step is recorded in the TPM | TPM yes. Measured boot is done by GRUB and systemd-boot |
| IOMMU, no passthrough | DMA from devices is translated | Often on for Intel. Some setups use `iommu=pt` |
| Kernel lockdown: integrity | Root can't modify the running kernel | Ubuntu and Fedora enable it when Secure Boot is on |
| kexec disabled | No booting a new kernel from inside the running one | No, you set it at boot |
| BPF LSM active | EAC's eBPF programs can attach to security hooks | Ubuntu 26.04+ yes, others vary |
| Signed modules only | Every loaded kernel module is signed with a recognized key | Breaks with self-signed DKMS modules |

The keys Epic accepts, as listed in October: **Canonical** (Ubuntu, Mint and other Ubuntu-based distros), **Fedora**, **Universal Blue** (Bazzite, Bluefin, Aurora), **Debian**, **openSUSE/SUSE**, **Rocky Linux**, and the **Microsoft UEFI CA** that signs shim. Epic said it would publish this list and accept pull requests to add more.

Epic's setup guide on [easy.ac](https://www.easy.ac/support/articles) explains the boot settings. OMG! Ubuntu reports that it amounts to adding a GRUB drop-in file with "a couple of commands". Follow Epic's guide rather than copying kernel parameters from forums, since the exact list may change during the beta. If your system doesn't qualify, Fortnite shows an error when it starts. Epic says that **won't get you banned**.

## Check your PC in 30 seconds

This script only reads what the kernel exposes, so it doesn't need root. It's my own rough check, not Epic's tool, and passing doesn't guarantee your keys are on Epic's list:

```bash
#!/usr/bin/env bash
# Rough pre-flight check for Easy Anti-Cheat Linux v2 (Fortnite beta).
# Not Epic's tool: it only reads what the kernel exposes. Run as a normal user.
pass(){ printf '  PASS  %s\n' "$1"; }
fail(){ printf '  FAIL  %s\n' "$1"; }

if mokutil --sb-state 2>/dev/null | grep -q 'SecureBoot enabled'; then
  pass "Secure Boot enabled"; else fail "Secure Boot is off"; fi

if [ "$(cat /sys/class/tpm/tpm0/tpm_version_major 2>/dev/null)" = 2 ]; then
  pass "TPM 2.0 present"; else fail "no TPM 2.0 found"; fi

if [ -n "$(ls /sys/class/iommu 2>/dev/null)" ]; then
  t=$(cat /sys/kernel/iommu_groups/0/type 2>/dev/null)
  if [ "$t" = identity ]; then fail "IOMMU on, but in passthrough mode"
  else pass "IOMMU on (${t:-unknown})"; fi
else fail "IOMMU off"; fi

lockdown=$(grep -o '\[[a-z]*\]' /sys/kernel/security/lockdown 2>/dev/null)
if [ "$lockdown" = "[integrity]" ]; then pass "kernel lockdown: integrity"
else fail "kernel lockdown: ${lockdown:-unavailable} (needs integrity)"; fi

if [ "$(cat /proc/sys/kernel/kexec_load_disabled)" = 1 ]; then
  pass "kexec disabled"; else fail "kexec still allowed"; fi

if grep -qw bpf /sys/kernel/security/lsm; then
  pass "BPF LSM active"; else fail "BPF LSM not in the active LSM list"; fi

if (( $(cat /proc/sys/kernel/tainted) & 8192 )); then
  fail "an unsigned kernel module is loaded"; else pass "no unsigned modules loaded"; fi
```

Save it as `eac-check.sh` and run `bash eac-check.sh`. The last check reads bit 13 of the kernel taint flags, which is set when an unsigned module has been loaded since boot. `mokutil` comes from the `mokutil` package if you don't have it.

Here's what it printed on my Ubuntu 26.10 mini PC, which has an Intel Alder Lake-N chip and Secure Boot turned off in the firmware:

![Terminal: the check script on Ubuntu 26.10 fails Secure Boot, kernel lockdown and kexec, and passes TPM 2.0, IOMMU, BPF LSM and signed modules](/static/img/fortnite-linux-check.svg){: width="1000" height="440"}

Three of the failures come from one cause. With Secure Boot off, Ubuntu doesn't turn on lockdown. Enable Secure Boot in the firmware, boot the stock signed kernel, and lockdown switches to integrity by itself. That leaves kexec, which is the setting Epic's GRUB drop-in takes care of.

A word of caution before you change firmware settings. My firmware reports "Setup Mode", which means it has no Secure Boot keys enrolled. If you've ever cleared the keys, restore the factory defaults in the firmware setup before you enable Secure Boot. Otherwise the Microsoft-signed shim won't boot. If you use full-disk encryption that unlocks with the TPM, have your recovery key ready, because changing Secure Boot state changes the TPM measurements.

## Distro by distro

- **Ubuntu 26.04 LTS and newer:** the easiest route. Canonical signs the kernel and the Nvidia driver packages from the archive, Secure Boot turns on lockdown, and the BPF LSM is already active. You only need Secure Boot on and Epic's GRUB file.
- **Fedora:** tested by Epic. Secure Boot and lockdown work with the stock kernel. The catch is Nvidia from RPM Fusion: akmods builds the module on your PC and signs it with a key you enroll yourself, and that key isn't one Epic recognizes.
- **Bazzite (and other Universal Blue images):** tested, and Universal Blue's key is on the list. Bazzite already ships signed Nvidia images, so this is probably the smoothest gaming-focused option.
- **CachyOS:** tested and credited, but CachyOS normally runs its own kernels. Expect to use a separate signed kernel entry for Fortnite. One user on XDA reported having to reboot into it every time they want to play. That's a single report, but it matches how Epic describes the setup.
- **Omarchy:** DHH announced that Omarchy 4.6 adds Secure Boot support for Fortnite. New installs switch from Limine to systemd-boot, and the kernel is signed with Omarchy's own key (stored in an HSM). It's opt-in and x86_64 only, and turning it on disables hibernation. At the time of writing, 4.6 was still a release candidate.
- **Arch, Gentoo, NixOS, custom kernels:** you can usually enable Secure Boot with `sbctl`, but you'd be signing with your own key, which isn't on Epic's list. These systems won't qualify until Epic adds more keys.

Epic's FAQ suggests a practical setup: keep **a second boot entry** that meets the requirements and pick it only when you want to play protected games. Use your usual kernel the rest of the time.

## Why the Steam Deck and Steam Machine can't play

This is the part of the announcement that made the headlines. Epic's Q&A says:

> "Steam Deck and Steam Machine do not currently support the Secure Boot features that Easy Anti-Cheat v2 relies on. Fortnite will support Steam's devices if they support Secure Boot in their BIOS settings and sign SteamOS, or help deliver an alternate solution to Linux anticheat. The ball is in Valve's court."

The problem is in the firmware, not in Proton. According to Epic, the firmware on Valve's devices doesn't support the Secure Boot features EAC v2 needs, and SteamOS isn't signed with a key any anti-cheat could check. Without that, EAC v2 can't tell a stock SteamOS from one running a modified kernel. Bazzite, which is on Epic's list, doesn't help on the Deck for the same reason: the firmware doesn't support Secure Boot.

![Comparison: a Linux desktop or laptop with Secure Boot, TPM 2.0 and a distro-signed kernel can run Fortnite, while Steam Deck and Steam Machine firmware has no Secure Boot option and SteamOS is unsigned](/static/img/fortnite-linux-deck.svg){: width="1000" height="496"}

Valve could fix this with a firmware update and a signed SteamOS. Whether it wants to is another matter: a locked boot chain would change how open the Deck is today. I couldn't find a public response from Valve yet. If you were deciding between the two boxes, see [Steam Machine vs Steam Deck](/steam-machine-vs-steam-deck/). As of today, neither can play Fortnite, but a regular Linux PC can.

## What this means beyond Fortnite

Fortnite is the test. Epic says it will make EAC v2 available to other developers once it has been tested in Fortnite, and it's asking more distro maintainers to get in touch. Games that already use the old Linux EAC can choose between the old version and v2.

That could matter more than Fortnite itself. Most big multiplayer games that don't work on Linux today are blocked by anti-cheat, not by Proton. GamingOnLinux keeps an [anti-cheat compatibility list](https://www.gamingonlinux.com/anticheat/) if you want to see what's still blocked. A kernel-driver-free anti-cheat that studios trust would change that list. The cost is that Linux gaming would start to depend on Secure Boot and distro-signed kernels, which much of the Linux community has always been free to ignore.

![Fortnite gameplay screenshot: a sunny town street with a ruined brick tower, wooden buildings and an old car](/static/img/fortnite-linux/gameplay.webp){: width="1600" height="900"}
*On Linux you get the same Windows build of Fortnite, just running through Proton. Official screenshot: Epic Games.*

For now, if you're on Ubuntu, Fedora or Bazzite with a reasonably recent PC, run the script, turn on Secure Boot, and you can probably be playing tonight. On a Steam Deck, it's up to Valve.

## Sources

- [OMG! Ubuntu: Fortnite is now playable on Linux (in beta)](https://www.omgubuntu.co.uk/2026/12/fortnite-for-linux-is-now-in-beta)
- [Linuxiac: Fortnite is finally playable on Linux thanks to Easy Anti-Cheat v2](https://linuxiac.com/fortnite-is-finally-playable-on-linux-thanks-to-easy-anti-cheat-v2/)
- [XDA: EAC Linux v2 is finally here, but not SteamOS yet](https://www.xda-developers.com/eac-linux-v2-is-finally-here-as-fortnite-becomes-playable-through-proton-but-not-steamos-yet/)
- [Hardware Busters: Epic says the Steam Deck is Valve's problem](https://hwbusters.com/news/fortnite-on-linux-is-now-in-beta-and-epic-says-the-steam-deck-is-valves-problem/)
- [Hardware Busters (October): EAC v2 wants Secure Boot, a TPM, and not your Steam Deck](https://hwbusters.com/news/fortnite-on-linux-is-coming-and-easy-anti-cheat-v2-wants-secure-boot-a-tpm-and-not-your-steam-deck/)
- [Techaeris: Fortnite on Linux beta goes live as Omarchy adds Secure Boot](https://techaeris.com/2026/12/02/fortnite-on-linux-beta-omarchy-secureboot/)
- [Epic: EAC Linux v2 brings Fortnite to Linux in beta](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta)
- [Easy Anti-Cheat support articles (Linux setup)](https://www.easy.ac/support/articles)
