---
title: "Best TUI Email Clients in 2026"
seo_title: "Best Terminal Email Clients for Linux and macOS (2026)"
description: "The best terminal email clients in one table: aerc, NeoMutt, TideMail, Matcha, meli, Alpine, tmail and Himalaya, and how each signs in to Gmail and Outlook."
date: 2026-12-26
categories: [cli, linux, macos]
image: /static/img/og/tui-email-clients-header.png
thumbnail: /static/img/tui-email-clients-header.svg
card: /static/img/cards/best-tui-email-clients-2026.webp
---

![Best TUI email clients in 2026: a terminal inbox with three unread messages](/static/img/tui-email-clients-header.svg){: width="1000" height="360"}

If you want a terminal email client that works soon after you install it, start with **TideMail**. If you want one you can shape around Vim keys, patches and several accounts, use **aerc**. **NeoMutt** is still the one to pick if you enjoy writing your own config.

The hard part is usually signing in. Gmail wants an app password or OAuth, and Outlook.com accepts only OAuth, so I checked how each client handles both.

![TideMail with a purple theme: folders on the left, a unified inbox with coloured tags at the top and an open message below](/static/img/photos/shot-tidemail.webp){: width="1600" height="1038" loading="lazy"}
*TideMail with its unified inbox and tags. Image: TideMail project, via [The Terminal Index](https://cli.masoko.net/tools/tidemail/).*

## The short version

| Client | Written in | Gmail | Outlook.com | Pick it for |
|---|---|---|---|---|
| [TideMail](#tidemail) | Go | app password | built-in OAuth | the easiest start |
| [aerc](#aerc) | Go | app password | OAuth with a helper | Vim keys, patches, many accounts |
| [NeoMutt](#neomutt) | C | app password or OAuth script | OAuth script | full control |
| [Matcha](#matcha) | Go | app password or your own OAuth app | your own OAuth app | Markdown mail and a modern look |
| [meli](#meli) | Rust | app password or your own OAuth app | OAuth token from a helper | JMAP, notmuch and Usenet |
| [Alpine](#alpine) | C | app password or your own OAuth app | built-in OAuth | menus that show you every key |
| [tmail](#tmail) | Rust | app password or your own OAuth app | your own OAuth app | seeing a conversation as a map |
| [Himalaya](#himalaya) | Rust | app password or OAuth with a helper | OAuth with a helper | scripts |

All eight run on Linux and macOS. "Your own OAuth app" means registering an app with Google or Microsoft yourself, which takes a while.

## Signing in to Gmail and Outlook

![Gmail accepts an app password once 2-Step Verification is on, while Outlook.com needs OAuth and has IMAP switched off until you enable it](/static/img/tui-email-clients-signin.svg){: width="1000" height="418"}

### Gmail

Your normal Google password won't work. For a personal account, the quickest way in is an **app password**:

1. Turn on 2-Step Verification.
2. Create a password at [myaccount.google.com/apppasswords](https://myaccount.google.com/apppasswords).
3. Use it in your mail client in place of your own.

IMAP is [always on](https://support.google.com/mail/answer/7126229) for personal accounts now, so there's no setting to look for. [Google's help page](https://support.google.com/accounts/answer/185833) lists who can't create an app password: work and school accounts, accounts with Advanced Protection, and accounts that use only security keys for 2-Step Verification. Those need OAuth.

App passwords also stop working when you change your Google password, so expect to create a new one then.

### Outlook.com

Microsoft [requires OAuth](https://support.microsoft.com/en-us/office/pop-imap-and-smtp-settings-for-outlook-com-d088b986-291d-42b8-9564-9c414e2aa040) for IMAP and SMTP. IMAP is also off by default. Turn it on first under **Settings > Mail > Forwarding and IMAP**.

### Microsoft 365 at work

If your client or a script still sends through Exchange Online with a password, that's about to end. Microsoft will [start disabling it by default](https://techcommunity.microsoft.com/blog/exchange/reminder-smtp-auth-basic-authentication-will-be-disabled-by-default-soon/4583078) toward the end of January 2027, gradually. Admins can exempt up to 50 mailboxes until March 31, 2027. OAuth isn't affected.

## The easiest to set up

### TideMail

[TideMail](https://cli.masoko.net/tools/tidemail/) sets up everything inside the app, so there's no config file to edit. Run `tidemail`, press `M` and add an account. Gmail, Outlook, Yahoo and iCloud already have their server settings filled in.

It has a unified inbox, push for new mail, 54 themes and a few seconds to undo a send with `Ctrl+Z`. It also shows where each link really goes and flags the ones whose label names a different site. AI features exist, but they stay off until you add a provider.

Outlook sign-in works without registering anything, because TideMail uses Thunderbird's public app ID. Gmail needs an app password for now: its Google sign-in is waiting for Google's approval.

```bash
brew install tidemail
yay -S tidemail-bin   # Arch (AUR)
```

It's a young project: the repository dates from May 2026, and one person maintains it.

### Matcha

[Matcha](https://cli.masoko.net/tools/matcha/) also asks for your account on the first run. You write in Markdown, and it can show pictures in Kitty, Ghostty, WezTerm, Foot and iTerm2. Remote images don't load until you ask, which keeps senders from seeing when you opened a message. There's a plugin marketplace too.

![Matcha with three panes: folders, a list of messages and an open message with a numbered checklist](/static/img/photos/shot-matcha.webp){: width="1200" height="800" loading="lazy"}
*Matcha's split view. Image: Matcha project, via [The Terminal Index](https://cli.masoko.net/tools/matcha/).*

```bash
brew install --cask floatpane/matcha/matcha   # macOS
sudo snap install matcha                      # Linux
winget install --id=floatpane.matcha          # Windows
```

On Linux, skip Homebrew: the [install guide](https://github.com/floatpane/matcha/blob/master/docs/docs/installation.md) says it only has nightly builds there. If you use Gmail with OAuth, your own Google app stays in testing mode and signs you out every 7 days. An app password avoids that.

### tmail

[tmail](https://cli.masoko.net/tools/tmail/) draws each conversation as a map, so you can see who replied to whom. It finds your provider's servers from your address, keeps a local copy of your mail and works with the mouse.

![tmail with a list of conversations on the left and two connected message boxes on a dotted workspace](/static/img/photos/shot-tmail.webp){: width="1600" height="900" loading="lazy"}
*tmail 1.0.6 with its built-in sample mailbox.*

You can look around before you add an account:

```bash
cargo install tmail
tmail --demo
```

It's the newest one here, with a repository created in September 2026, so I'd try it on a second account first.

## The configurable ones

### aerc

[aerc](https://cli.masoko.net/tools/aerc/) opens messages, replies and even shells in tabs. You write in your own editor inside aerc, and you can switch back to the inbox while a reply is half finished. Patches are highlighted, which helps if you work with projects that use mailing lists.

![aerc showing an emailed patch with removed lines in red and added lines in green](/static/img/photos/shot-aerc.webp){: width="1600" height="900" loading="lazy"}
*aerc 0.22.0 with a patch from a demo mailbox, in its Nord style.*

It supports IMAP, JMAP, Maildir, mbox and notmuch. A wizard sets up your first account, and the result is one short block in `~/.config/aerc/accounts.conf`. This is the Gmail version from [aerc's wiki](https://man.sr.ht/~rjarry/aerc/providers/gmail.md):

```ini
[gmail]
from     = Your Name <you@gmail.com>
source   = imaps://you%40gmail.com:APP_PASSWORD@imap.gmail.com
outgoing = smtps://you%40gmail.com:APP_PASSWORD@smtp.gmail.com
default  = INBOX
postpone = [Gmail]/Drafts
```

The `@` in your address has to be written as `%40`. To keep the password out of the file, use `source-cred-cmd` and `outgoing-cred-cmd` with a password manager. For Outlook, the wiki uses a helper called [oama](https://github.com/pdobsan/oama).

```bash
brew install aerc
sudo pacman -S aerc
sudo apt install aerc
```

### NeoMutt

[NeoMutt](https://cli.masoko.net/tools/neomutt/) is Mutt with years of community patches, including the sidebar and notmuch search. Nearly everything can be changed: colours, keys, the index, and what happens in each folder.

![NeoMutt with a folder sidebar, a message list at the top and a patch open below](/static/img/photos/shot-neomutt.webp){: width="1600" height="900" loading="lazy"}
*NeoMutt 20260616 with the same demo mailbox and about 20 lines of config.*

That's also the catch, because you'll write that config yourself. For Outlook it ships a script, [mutt_oauth2.py](https://github.com/neomutt/neomutt/tree/main/contrib/oauth2), and you supply the app registration.

```bash
brew install neomutt
sudo pacman -S neomutt
sudo apt install neomutt
```

### meli

[meli](https://cli.masoko.net/tools/meli/) can show IMAP, JMAP, Maildir, mbox, notmuch and Usenet accounts side by side. Version 0.9.0, from November, added CardDAV contacts, shell completions and passwords read from a command.

![meli with several accounts in the sidebar and a long, dense message list](/static/img/photos/shot-meli.webp){: width="1592" height="937" loading="lazy"}
*meli's compact list, in an older version. Image: meli project, via [The Terminal Index](https://cli.masoko.net/tools/meli/).*

```bash
brew install meli
cargo install meli
```

Ubuntu 26.10 still packages 0.8.13, so use one of the commands above for the new features. When you upgrade, meli offers to convert your config. Back it up first.

## The classic

### Alpine

[Alpine](https://alpineapp.email/) is the successor to Pine, and it's the easiest client here to use without learning anything first. The keys you can press are always listed at the bottom of the screen.

![Alpine with eight demo messages and two rows of key hints at the bottom](/static/img/photos/shot-alpine.webp){: width="1600" height="836" loading="lazy"}
*Alpine 2.26 with the demo mailbox, title bar cropped.*

It's also one of the simplest for Outlook: Alpine is [registered with Microsoft](https://alpineapp.email/alpine/alpine-info/misc/xoauth2.html), so you open a link, approve it and go back. Gmail with OAuth needs your own Google app.

```bash
brew install alpine
sudo apt install alpine
```

## For scripts

### Himalaya

[Himalaya](https://cli.masoko.net/tools/himalaya/) isn't a full-screen app. Each command does one thing and exits, and `--json` makes the output easy to use in a script:

```bash
himalaya envelope list
himalaya message read 42
himalaya envelope search --json from:alice
```

![Terminal output of himalaya envelope list with three messages](/static/img/photos/shot-himalaya.webp){: width="586" height="253" loading="lazy"}
*Listing an inbox with Himalaya. Image: Himalaya project, via [The Terminal Index](https://cli.masoko.net/tools/himalaya/).*

Version 3.0, from November 26, removed the setup wizard and refuses to load a config with settings it doesn't know. Many older guides won't work with it, so start from the examples for Gmail, Outlook, iCloud and Proton in the [README](https://github.com/pimalaya/himalaya#configuration). If you're upgrading, read the project's `MIGRATION.md` first.

There's also [himalaya-tui](https://github.com/pimalaya/himalaya-tui), a three-pane interface that uses the same config. It has no release yet, so you'd have to build it yourself.

```bash
brew install himalaya
cargo install --locked himalaya
```

## What about HTML email?

Newsletters and receipts are where terminal clients struggle most. The usual approach is to turn HTML into text, and sometimes the layout suffers. TideMail, Matcha and tmail can also show images if your terminal supports them.

If a message is unreadable, open it in your browser. In TideMail that's `Ctrl+B`, and it blocks tracking.

If you see empty boxes instead of icons, [install a Nerd Font]({% post_url 2026-07-23-nerd-fonts-what-why-how-to-install %}).

## Which one should you pick?

![Pick TideMail for an easy start, aerc for Vim keys and patches, NeoMutt for full control, Alpine for on-screen keys, meli for JMAP and Usenet, Himalaya for scripts](/static/img/tui-email-clients-pick.svg){: width="1000" height="394"}

- **You've never used one:** TideMail, or Alpine if you prefer something long established.
- **Vim keys, git patches, several accounts:** aerc.
- **You want to control every detail:** NeoMutt.
- **Outlook.com without registering an app:** TideMail or Alpine.
- **JMAP, notmuch or Usenet:** meli.
- **Scripts and cron jobs:** Himalaya.

They all work over IMAP, so you can try one next to your current mail app. Just remember that it's the same mailbox: anything you delete in one is gone from the other too.

For more terminal tools, see the [best TUI file managers]({% post_url 2026-07-23-best-tui-file-managers-2026 %}), the [best TUI music players]({% post_url 2026-12-23-best-tui-music-players-2026 %}) and the [email and chat category](https://cli.masoko.net/categories/email-chat-feeds/) on [The Terminal Index](https://cli.masoko.net/), the directory of terminal tools I run.

*Versions, sign-in methods and install commands checked on December 26, 2026 against each project's documentation and package pages. I ran aerc, NeoMutt, Alpine and tmail with demo mailboxes to take the screenshots. I haven't tested the Gmail and Outlook sign-ins myself.*
