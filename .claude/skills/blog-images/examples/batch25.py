import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "postedit.py")).read())

# best TUI music players 2026 (2026-12-23)
S = "best-tui-music-players"
m = [box(590, 62, 370, 236, "panel", "line", rx=14)]
m += [T(614, 98, "▶ now playing", 15, "green", bold=True, mono=True), T(936, 98, "2:20", 15, "muted", mono=True, anchor="end")]
hs = [44, 78, 104, 92, 66, 84, 110, 72, 50, 62, 38, 24]
for i, h in enumerate(hs):
    m += [box(614 + i * 27.2, 232 - h, 20, h, "green", None, rx=3)]
    if h > 80:
        m += [box(614 + i * 27.2, 232 - h, 20, h - 80, "yellow", None, rx=3)]
m += [box(614, 258, 322, 8, "line", None, rx=4), box(614, 258, 200, 8, "green", None, rx=4)]
header(IMG + "tui-music-players-header.svg", "CLI · music", ["Best TUI music", "players in 2026"],
       "Ten terminal players for local files, Spotify and home servers", chip="kew nirvana", accent="green", motif=m)
cards(IMG + "tui-music-players-pick.svg", [
    dict(name="kew", icon="folder", desc="A folder of music and almost no setup"),
    dict(name="cmus", icon="terminal", desc="Old machines, SSH and Vim habits"),
    dict(name="termusic", icon="rss", desc="Podcasts next to your music"),
    dict(name="cliamp", icon="cloud", desc="Files, radio, Plex and Spotify in one place"),
    dict(name="spotify_player", icon="speaker", desc="Only Spotify; ncspot is the lighter option"),
    dict(name="rmpc or lyrtui", icon="server", desc="A home server: rmpc for MPD, lyrtui for Lyrion"),
], title="Pick by where your music lives")
flow(IMG + "tui-music-players-server.svg", "How a client and server setup works", [
    dict(t="rmpc or lyrtui", d="in your terminal", state="blue"),
    dict(t="MPD or Lyrion", d="holds the library", state="green"),
    dict(t="Speakers", d="any room", state="yellow")],
    arrows=[("control", "blue", None), ("audio", "green", None)],
    note="Close the terminal and the music keeps playing.")
header_md(S, "tui-music-players-header.svg", "Best TUI music players in 2026: a terminal player with a spectrum visualizer and progress bar")
insert_after(S, "These two don't hold your music.", "tui-music-players-server.svg", "rmpc or lyrtui in your terminal controls an MPD or Lyrion server, and the server sends the audio to the speakers")
insert_after(S, "## Which one should you pick?", "tui-music-players-pick.svg", "Pick kew for a folder of music, cmus for old machines and SSH, termusic for podcasts, cliamp for many sources, spotify_player for Spotify, rmpc or lyrtui for a home server")
