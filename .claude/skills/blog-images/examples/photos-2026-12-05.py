# Dec 2026: one raster image (free-licensed photo or real screenshot) per post that had only vector art.
# Photos fetched with scripts/commons.py get; screenshots recorded with vhs on a demo copy of this repo.
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
import commons
commons.own("shot-eza", "eza -l --icons --git and eza --grid in this blog's repo, recorded with vhs.")
commons.own("shot-eza-tree-icons", "eza --tree --icons rendered with JetBrainsMono Nerd Font: every file type gets its own glyph.")
commons.own("shot-yazi", "Yazi browsing this blog's _posts folder, with a live preview of the selected post.")
commons.own("shot-lazygit", "lazygit on a copy of this blog's repo: commits on the left, the selected commit's diff on the right.")
P = [
 ("free-windows-software", "windows-laptop-store", "A Windows laptop on display in an electronics store"),
 ("rpi-software", "rpi-old-and-new", "An original Raspberry Pi next to newer Raspberry Pi boards"),
 ("web-cameras", "webcam-outdoor", "An outdoor webcam mounted on a balcony, looking over a snowy city"),
 ("iptables-exmple", "network-cable-closet", "A tangle of blue network cables in a server closet"),
 ("python-modules-i-use", "python-code-screen", "Python code in an editor next to a matplotlib plot"),
 ("rpi-os-distributions", "rpi-1-400-5", "A Raspberry Pi 1, a Raspberry Pi 400 keyboard computer and a Raspberry Pi 5"),
 ("How to Host Multiple Python Apps", "server-rack-technician", "A technician with a laptop working on a server rack"),
 ("How-to-translate-your-flask-site", "dictionaries", "A row of dictionaries in several languages"),
 ("How-to-make-win-10-auto-login", "windows-key", "A single Windows key cap from a keyboard"),
 ("DNS-Filtering", "home-router-o2", "A home broadband router with its status lights on"),
 ("LetsEncrypt-Certificates", "padlock-red", "A red padlock hanging on a metal post"),
 ("Install-MQTT-Broker", "rpi5-angle", "A Raspberry Pi 5 board seen from an angle"),
 ("ssh-without-password", "padlock-keys", "A brass padlock with its keys on a wooden table"),
 ("Ubuntu-Customizations-CLI", "ubuntu-laptop", "A laptop showing the Ubuntu boot screen"),
 ("mount-sama-share-fstab", "nas-synology", "A two-bay Synology NAS"),
 ("set-git-origin", "github-mug", "Two GitHub 'social coding' mugs"),
 ("ubuntu-rename-bluetooth-device", "bluetooth-speaker", "A JBL Flip Bluetooth speaker on a wooden table"),
 ("how-i-like-my-ubuntu", "ubuntu-laptop-system76", "A System76 laptop running Ubuntu with the GNOME desktop"),
 ("squeezelite-wont-mix-with-user-audio", "hifi-speakers", "A pair of white KEF bookshelf speakers with a Hegel amplifier"),
 ("Setting-Up-WireGuard-VPN-on-MikroTik", "mikrotik-hap-ac2", "A MikroTik hAP ac2 router in front of its box"),
 ("best-ls-alternatives-2026", "shot-eza", "eza listing a project with icons, git status and a file grid in a terminal"),
 ("best-tui-file-managers-2026", "shot-yazi", "The Yazi file manager in a terminal with three panes and a file preview"),
 ("nerd-fonts-what-why-how-to-install", "shot-eza-tree-icons", "A terminal tree view where each folder and file type has its own Nerd Font icon"),
 ("lets-encrypt-64-day-certificates", "three-padlocks", "Three padlocks: two combination locks and one with a key"),
 ("vibe-coding-vs-spec-driven-development", "developers-laptop", "Two developers talking over a laptop"),
 ("brotli2shell-cve-2026-111497", "data-center-blue", "Rows of servers lit blue in a data center"),
 ("convert-wordpress-to-static-site", "wordcamp-cubes", "A pyramid of WordPress-branded cubes at WordCamp Asia 2025"),
 ("php2shell-php-vulnerabilities-october-2026", "php-elephpant", "A blue plush elePHPant, the PHP mascot"),
 ("lxd-incus-auth-bypass-cve-2026-112816", "container-terminal", "A container ship being loaded under cranes at a container terminal in Hamburg"),
 ("raspberry-pi-price-rise-which-pi-to-buy", "rpi5-board-dark", "A Raspberry Pi 5 board on a black background"),
 ("wordpress-core-upgrade-rce-cve-2026-119977", "wordcamp-contributors", "Contributors at the end of Contributor Day at WordCamp Asia 2025"),
 ("upgrade-ubuntu-26-04-to-26-10", "ubuntu-release-cake", "An Ubuntu release party cake with the release logo on top"),
 ("linux-kernel-tcp-rce-cve-2026-98432", "data-center-technicians", "Two technicians checking network cabling in a data center rack"),
 ("asahi-linux-mit-to-gpl-llm-code-laundering", "macbook-air-m1", "An open Apple MacBook Air with the M1 chip"),
 ("home-assistant-2026-11-hacs-marketplace", "home-assistant-frontend", "The Home Assistant web dashboard with rooms, media and controls"),
 ("codeberg-domain-suspended-namesilo", "codeberg-fosdem", "The Codeberg and Forgejo stand at FOSDEM 2024"),
 ("free-static-site-hosting-custom-domain", "home-server-equipment", "A small home server setup: modem, router and drives on a desk"),
 ("free-dns-ad-blocking-adguard-dns-alternatives", "home-router", "A black home router with an antenna"),
 ("nginx2root-cve-2026-123007", "data-center-aisle", "A long aisle between server racks in a data center"),
 ("trending-tui-tools-november-2026", "shot-lazygit", "lazygit in a terminal showing commits and a diff"),
 ("raspberry-pi-kernel-cve-2026-98432", "rpi5-active-cooler", "A Raspberry Pi 5 with the official active cooler fitted"),
 ("shirudo-ebpf-shields-openai-cisco", "wikimedia-servers", "Servers and network cabling in a data center rack"),
 ("ai-made-self-hosting-fun-again", "home-server-debian", "A small home server with a Tux sticker, running Debian"),
 ("android-17-local-network-permission-self-hosted", "android-phone", "An Android phone showing its home screen"),
 ("lastfm-api-pro-required-alternatives", "turntable-vinyl", "A vinyl record spinning on a turntable"),
 ("plex-thetvdb-ending-switch-to-tmdb", "living-room-tv", "A bright living room with a TV and a laptop"),
 ("reddit-rss-feeds-discontinued-alternatives", "newspaper-stack", "A tall stack of old newspapers"),
]
for slug, name, alt in P:
    commons.place(slug, name, alt, caption=None)
