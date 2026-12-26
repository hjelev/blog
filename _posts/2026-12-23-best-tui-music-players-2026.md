---
title: "Best TUI Music Players in 2026"
seo_title: "Best Terminal Music Players for Linux and macOS (2026)"
description: "The best terminal music players for Linux, macOS and Windows in one table: cmus, kew, cliamp, rmpc, termusic, musikcube, ncspot, spotify_player and more."
date: 2026-12-23
categories: [cli, linux, macos]
image: /static/img/og/tui-music-players-header.png
thumbnail: /static/img/tui-music-players-header.svg
card: /static/img/cards/best-tui-music-players-2026.webp
---

![Best TUI music players in 2026: a terminal player with a spectrum visualizer and progress bar](/static/img/tui-music-players-header.svg){: width="1000" height="360"}

The best terminal music player depends mostly on where your music lives. For a folder of files, start with **kew** or **cmus**. For Spotify, use **spotify_player** or **ncspot**. If your music is spread over files, radio, YouTube and a home server, try **cliamp**.

I compared ten players that are still maintained. One of them, **lyrtui**, is mine, so weigh my opinion of it accordingly. Each section links to the player's page on [The Terminal Index](https://cli.masoko.net/), the directory of terminal tools I run, where you'll also find the project's own links.

![The cliamp music player in a terminal with a green, yellow and pink spectrum visualizer above a three-track playlist](/static/img/photos/shot-cliamp.webp){: width="1600" height="900" loading="lazy"}
*cliamp playing a folder of demo tracks (version 1.57; the current release is 3.1).*

## The short version

| Player | Written in | Plays | Windows | Pick it for |
|---|---|---|---|---|
| [kew](#kew) | C | local files | yes | album art with almost no setup |
| [cmus](#cmus) | C | local files | no | a small, fast, Vim-style classic |
| [musikcube](#musikcube) | C++ | local files | yes | streaming your library to other devices |
| [termusic](#termusic) | Rust | local files, podcasts | yes | podcasts and tag editing |
| [cliamp](#cliamp) | Go | files, radio, Spotify, servers | yes | everything in one Winamp-style player |
| [rmpc](#rmpc) | Rust | an MPD server | no | the best-looking MPD client |
| [spotify_player](#spotify_player) | Rust | Spotify | yes | the most complete Spotify client |
| [ncspot](#ncspot) | Rust | Spotify | yes | a light Spotify client |
| [spotatui](#spotatui) | Rust | Spotify, files, radio, YouTube | yes | mixing Spotify with other sources |
| [lyrtui](#lyrtui) | Rust | a Lyrion server | yes | controlling speakers around the house |

All ten run on Linux and macOS. Every Spotify client here needs a **Spotify Premium** account.

## Players for local files

### kew

[kew](https://cli.masoko.net/tools/kew/) is the one I would hand to someone new to terminal players. Point it at your music folder once, then type part of a name:

```bash
kew path ~/Music
kew nirvana
```

The second command finds matching artists, albums or songs and builds a playlist from them. It has gapless playback, a spectrum visualizer, lyrics and a library browser. It takes its colours from the current album cover and shows the cover in full colour if your terminal supports Sixel.

![kew showing a large album cover above track details, a spectrum visualizer and a progress bar](/static/img/photos/shot-kew.webp){: width="570" height="548" loading="lazy"}
*kew with album art and its spectrum visualizer. Image: kew project, via [The Terminal Index](https://cli.masoko.net/tools/kew/).*

```bash
brew install kew       # macOS or Linux
sudo pacman -S kew     # Arch
sudo apt install kew   # recent Ubuntu, older version
```

### cmus

[cmus](https://cli.masoko.net/tools/cmus/) has been around since 2004 and still gets releases. It's small and fast, plays local files and has Vim-style keys and commands. There is no album art and no visualizer, so it also suits old machines and SSH sessions.

![cmus library view with artists and albums on the left and the tracks of a Nouvelle Vague album on the right](/static/img/photos/shot-cmus.webp){: width="677" height="436" loading="lazy"}
*cmus in its library view. The screenshot is from version 2.4.3. Image: cmus project, via [The Terminal Index](https://cli.masoko.net/tools/cmus/).*

Start `cmus`, then add your music with `:add ~/Music`. The keys that matter most:

| Key | Action |
|---|---|
| `1` to `7` | switch views (library, playlist, queue, file browser and so on) |
| `x` / `c` | play / pause |
| `z` / `b` | previous / next track |
| `/` | search |

```bash
brew install cmus
sudo pacman -S cmus
sudo apt install cmus
```

Version [2.13.1](https://github.com/cmus/cmus/releases), from December 14, fixes a security bug in which a malicious WAV file could write past the end of a memory buffer. Ubuntu 26.10 still packages 2.12.0, so if you play files from people you don't know, use the Homebrew or Arch version.

### musikcube

[musikcube](https://cli.masoko.net/tools/musikcube/) is a player and a small streaming server in one. The server is on by default, and the companion Android app, musikdroid, can stream from it or control it remotely. It also runs well on a Raspberry Pi connected to a stereo.

![musikcube with a list of artists on the left, tracks grouped by album on the right and playback controls below](/static/img/photos/shot-musikcube.webp){: width="1369" height="742" loading="lazy"}
*Browsing by artist in musikcube. Image: musikcube project, via [The Terminal Index](https://cli.masoko.net/tools/musikcube/).*

Keep that server on your local network. The project's own [README](https://github.com/clangen/musikcube) says it isn't safe to expose: there is no TLS, and the password is stored in plain text.

```bash
brew install musikcube
choco install musikcube   # Windows
```

The latest release is from September 2025, but the repository is still active.

### termusic

[termusic](https://cli.masoko.net/tools/termusic/) handles podcasts as well as music, and it has a built-in tag editor for cleaning up a messy library. It can also download tracks through [yt-dlp](https://cli.masoko.net/tools/yt-dlp/). Covers show in Kitty and iTerm2 by default, and Sixel needs a build with that feature turned on.

![termusic tag editor with search results for a Madonna song on the left and the lyrics on the right](/static/img/photos/shot-termusic.webp){: width="1600" height="1000" loading="lazy"}
*termusic's tag editor, looking up tags and lyrics for a song. Image: termusic project, via [The Terminal Index](https://cli.masoko.net/tools/termusic/).*

```bash
brew install termusic
sudo pacman -S termusic
```

## One player for everything

### cliamp

[cliamp](https://cli.masoko.net/tools/cliamp/) is a Winamp-inspired player that covers the most sources in this list: local files, internet radio, podcasts, Spotify, Navidrome, Plex, Jellyfin and Emby. Plugins add YouTube Music, Tidal, Qobuz, Bandcamp and others.

```bash
cliamp --auto-play ~/Music   # play a folder
cliamp setup                 # connect Spotify, Plex, Jellyfin...
```

Press `R` for a directory of more than 60,000 radio stations and `Ctrl+K` for all the keys.

```bash
brew install bjarneo/cliamp/cliamp
yay -S cliamp   # Arch (AUR)
```

Two things to know before you install:

- **Don't use `go install`.** The [README](https://github.com/bjarneo/cliamp) warns that it gives you version 1.63.2 instead of the current 3.x.
- **Upgrading from 2.5 breaks things.** Version 3 moved 11 providers to plugins and dropped Lua plugins.

## Spotify in the terminal

**Skip [spotify-tui](https://cli.masoko.net/tools/spotify-tui/).** It still has the most GitHub stars of any terminal music tool I track (over 19,000), so it tops many older lists, but its last release was in August 2021. Use one of these three instead.

### spotify_player

[spotify_player](https://cli.masoko.net/tools/spotify-player/) is the most complete of the three. It plays music itself or controls another device through Spotify Connect, and it has synced lyrics, cover art, a visualizer, mouse support and a daemon mode.

![spotify_player with a green progress bar at the top and a playlist table of tracks, artists and albums](/static/img/photos/shot-spotify-player.webp){: width="800" height="487" loading="lazy"}
*spotify_player with a playlist open, from an early version. Image: spotify_player project, via [The Terminal Index](https://cli.masoko.net/tools/spotify-player/).*

```bash
brew install spotify_player
sudo pacman -S spotify-player
```

### ncspot

[ncspot](https://cli.masoko.net/tools/ncspot/) aims to be a simple, light alternative to the official app. It has Vim keys, search, playlists and a queue, and it runs on the BSDs too, where Spotify has no app of its own. Album art is a build option, so your package may not include it.

![ncspot queue view with eleven tracks, the selected one in red, and the current track at the bottom](/static/img/photos/shot-ncspot.webp){: width="840" height="630" loading="lazy"}
*The ncspot queue. Image: ncspot project, via [The Terminal Index](https://cli.masoko.net/tools/ncspot/).*

```bash
brew install ncspot
sudo pacman -S ncspot
winget install hrkfdn.ncspot   # Windows
```

### spotatui

[spotatui](https://cli.masoko.net/tools/spotatui/) began as a fork of spotify-tui, which makes it the natural move if you still use the original. Spotify is now just one of its sources, next to local files, Subsonic/Navidrome, internet radio, YouTube and Qobuz, and one queue can mix tracks from different sources.

![spotatui with a purple synthwave visualizer, album cover, track list and synced lyrics](/static/img/photos/shot-spotatui.webp){: width="1000" height="586" loading="lazy"}
*spotatui with its Outrun visualizer, one of several styles. Image: spotatui project, via [The Terminal Index](https://cli.masoko.net/tools/spotatui/).*

```bash
yay -S spotatui-bin        # Arch (AUR)
winget install spotatui    # Windows
```

If you use `cargo install`, you get Spotify only unless you turn on the other features.

## Clients for a music server

These two don't hold your music. They control a server that does, which is useful when the speakers are in another room.

![rmpc or lyrtui in your terminal controls an MPD or Lyrion server, and the server sends the audio to the speakers](/static/img/tui-music-players-server.svg){: width="1000" height="273"}

### rmpc

[rmpc](https://cli.masoko.net/tools/rmpc/) is a client for [MPD](https://www.musicpd.org/), the Music Player Daemon. It has a three-column browser like [ranger](https://cli.masoko.net/tools/ranger/), album art, synced lyrics and a visualizer through [cava](https://cli.masoko.net/tools/cava/). You can change every key and most of the layout.

![rmpc with album art on the left, the queue on the right and a pink and blue spectrum visualizer](/static/img/photos/shot-rmpc.webp){: width="1444" height="807" loading="lazy"}
*rmpc with album art, the queue and the cava visualizer. Image: rmpc project, via [The Terminal Index](https://cli.masoko.net/tools/rmpc/).*

You need MPD running first, so this takes more setup than kew or cmus. In return, the music keeps playing when you close the client.

```bash
sudo pacman -S mpd rmpc
brew install mpd rmpc
```

If you've used ncmpcpp, rmpc is heavily inspired by it.

### lyrtui

I wrote [lyrtui](https://cli.masoko.net/tools/lyrtui/) for [Lyrion Music Server](https://lyrion.org/), the project formerly known as Logitech Media Server. It browses your library, radio and the server's streaming apps, and controls several players at once, including syncing them so every room plays the same thing. The accent colour follows the current album cover, and everything works with the mouse as well as the keyboard.

![lyrtui in album art mode: a large Valheim soundtrack cover on the left, playback controls and the queue on the right](/static/img/photos/shot-lyrtui.webp){: width="1600" height="900" loading="lazy"}
*lyrtui in its album art mode, with the interface coloured to match the cover.*

It's only useful if you run a Lyrion server. If you don't have one yet, a Raspberry Pi and [Squeezelite]({% post_url 2025-10-12-squeezelite-wont-mix-with-user-audio %}) are enough for a first room.

```bash
brew install hjelev/tap/lyrtui
cargo install lyrtui
```

## Why don't I see album art?

The player needs a terminal that can draw images. Kitty has its own graphics protocol, iTerm2 has another, and others use Sixel. If your terminal supports none of them, you'll see a blocky version of the cover or nothing at all. Inside [tmux](https://cli.masoko.net/tools/tmux/), images often fail even when the terminal itself supports them.

If you see empty boxes instead of icons, that's a font problem: [install a Nerd Font]({% post_url 2026-07-23-nerd-fonts-what-why-how-to-install %}).

## Which one should you pick?

![Pick kew for a folder of music, cmus for old machines and SSH, termusic for podcasts, cliamp for many sources, spotify_player for Spotify, rmpc or lyrtui for a home server](/static/img/tui-music-players-pick.svg){: width="1000" height="394"}

- **A folder of music and no patience for setup:** kew.
- **An old machine, SSH, or Vim habits:** cmus.
- **Podcasts too:** termusic.
- **Files, radio, Plex and Spotify in one place:** cliamp.
- **Only Spotify:** spotify_player, or ncspot if you want something lighter.
- **A home server:** rmpc for MPD, lyrtui for Lyrion.

For more terminal tools, see the [best TUI email clients]({% post_url 2026-12-26-best-tui-email-clients-2026 %}), the [best TUI file managers]({% post_url 2026-07-23-best-tui-file-managers-2026 %}), the [trending TUI tools]({% post_url 2026-11-25-trending-tui-tools-november-2026 %}) and all the [terminal music players](https://cli.masoko.net/collections/terminal-music-players/) on The Terminal Index. Its [music category](https://cli.masoko.net/categories/music-audio/) also covers visualizers and other audio tools.

*Versions, features and install commands checked on December 23, 2026 against each project's README, releases and package pages. I haven't run all ten side by side.*
