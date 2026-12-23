---
title: "Post-Quantum VPNs at Home: Tailscale 1.106, WireGuard v2 and the PSK You Can Add Today"
date: 2026-12-06
categories: [security, selfhosting, linux]
description: "Tailscale 1.106 adds a hybrid ML-KEM handshake and WireGuard v2 has started. What it protects, and how to add a WireGuard PSK on Linux and MikroTik."
seo_title: "Post-Quantum VPN: Tailscale 1.106, WireGuard v2, PSK"
image: /static/img/og/pq-vpn-header.png
thumbnail: /static/img/pq-vpn-header.svg
card: /static/img/cards/post-quantum-vpn-tailscale-wireguard-v2.webp
---

![Post-quantum VPNs at home: Tailscale 1.106 turns on ML-KEM-768 automatically, plain WireGuard can add a 256-bit preshared key today](/static/img/pq-vpn-header.svg){: width="1000" height="360"}

The first week of December was a big one for VPN cryptography. On 2 December Jason Donenfeld, who created WireGuard, [wrote to the WireGuard mailing list](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) that he has "already begun investigating updating the protocol for a WireGuard v2", with post-quantum cryptography as the reason. A day later Tailscale [released 1.106](https://tailscale.com/blog/pqc-key-exchange), which adds a post-quantum step to the handshake between your devices automatically.

![The gold-plated cryostat of an IBM Quantum System One, a chandelier of plates and wiring](/static/img/photos/ibm-quantum-system-one.webp){: width="1600" height="900" loading="lazy"}
*Photo: OJB Quantum, [CC BY 4.0](https://commons.wikimedia.org/wiki/File:IBM_Quantum_System_One.jpg), via Wikimedia Commons.*

Both are reacting to the same thing. The NSA has [urged an immediate move to quantum-safe crypto](https://arstechnica.com/security/2026/12/nsa-advises-immediate-transition-to-quantum-safe-crypto-what-you-should-know/), and Donenfeld's post points to recent "mathematical advances via AI" as one reason not to wait. Nobody can break WireGuard today. The worry is traffic someone records now and decrypts years later, once that's possible. So what does this mean for the VPN into your homelab? If you use Tailscale, mostly just update. If you run plain WireGuard, there's a five-minute step you can take this week.

> **TL;DR**
> - **Tailscale:** update every device to **1.106 or later**. The hybrid handshake turns on by itself when both ends have it. [Check it with `tailscale status`](#tailscale-1106-check-that-its-on).
> - **Plain WireGuard (wg-quick, MikroTik, a router):** add a **preshared key** to each peer. Donenfeld's own advice for now. [How-to below](#plain-wireguard-add-a-preshared-key).
> - **WireGuard v2:** early research only. No algorithms, no timeline, nothing to install.
> - **SSH** is already covered if you're on OpenSSH 10.0 or later. [Details](#the-rest-of-your-homelab).

## Why bother, if quantum computers can't do this yet?

WireGuard's handshake uses Curve25519, an elliptic-curve key exchange. A big enough quantum computer could break it. We don't know when, or whether, one will exist. The concern is called **"harvest now, decrypt later"**: someone records your encrypted traffic today and decrypts it once they can.

For most homelab traffic that's not much of a risk. Your Home Assistant dashboard from 2026 won't be worth much in 2036. And most of what goes through the tunnel is HTTPS, which modern browsers already protect with a hybrid post-quantum key exchange. The data that does matter is anything that stays secret for years: backups, documents, password manager syncs, SSH sessions with credentials in them.

There's also a cheap way to cover it, which makes it worth doing anyway.

## Tailscale 1.106: check that it's on

Since 1.106, when two devices that both run 1.106 or later set up a tunnel, they add **ML-KEM-768** (the post-quantum key exchange NIST standardized) on top of WireGuard's normal handshake. It's a hybrid: the session key depends on both, so it's at least as strong as plain WireGuard even if ML-KEM turned out to be weak. Tailscale says the design was reviewed with cryptographer Deirdre Connolly. There's nothing to turn on.

If either device is older, the pair silently falls back to plain WireGuard. So the one device you forgot to update, often a phone or an old Raspberry Pi, is the gap.

Check your version on each device:

```bash
tailscale version
```

From **1.106.4** on, you can see which connections use the new handshake. Peers using it get a `hybrid-pq` label in the verbose status:

```bash
tailscale status --verbose
```

Or check the protocol field, which reads `wg-v1-ts-pqh-v1` for a hybrid connection:

```bash
tailscale status --json | grep Protocol
```

### What Tailscale 1.106 doesn't cover

![What Tailscale 1.106 makes post-quantum: device-to-device tunnels when both ends run 1.106 or later. What stays classical: the coordination server connection, tailscale cert HTTPS certificates, Tailnet Lock signatures, and traffic recorded before you updated](/static/img/pq-vpn-tailscale-scope.svg){: width="1000" height="418"}

The hybrid step only covers the tunnel between your devices. According to [Tailscale's docs](https://tailscale.com/docs/concepts/post-quantum-cryptography), the connection to Tailscale's coordination server, the HTTPS certificates you get from `tailscale cert`, and Tailnet Lock signatures still use classical crypto. Tailscale also notes that its WireGuard setup doesn't use preshared keys. Its long-term plan is to hand out PSKs to devices automatically.

And it can't protect traffic that was already recorded before you updated.

If you run **Headscale** instead of Tailscale's own server: the new handshake happens between clients, but I haven't tested whether a Headscale-coordinated tailnet negotiates it. Check `tailscale status --json` on your own setup before you count on it.

## Plain WireGuard: add a preshared key

WireGuard has always had an optional extra: a **256-bit preshared key (PSK)** for each pair of peers. The handshake (Noise_IKpsk2) mixes it into the session keys. Without one, WireGuard uses 32 zero bytes in its place, which adds nothing.

Donenfeld's advice in his 2 December post is to use it. If you share the key over a secure channel that isn't the internet, then breaking the tunnel "comes down to breaking that 256-bit ChaCha20 key", which a quantum computer doesn't help with in any practical way. He calls this, and the variant below, "good solutions as things stand now."

![Without a PSK, a future attacker who breaks Curve25519 can decrypt recorded traffic. With a PSK shared offline, they also need the 256-bit key, which a quantum computer doesn't help with](/static/img/pq-vpn-psk-compare.svg){: width="1000" height="406"}

The catch is the "secure channel" part. A PSK you send over email or a chat app is only as safe as that app's encryption. For a homelab that's easy: you have both devices in your hands. Scanning a QR code off your own screen counts.

### On Linux (wg-quick)

Make one key **per pair of peers**:

```bash
wg genpsk
```

Add it to the `[Peer]` section on **both** sides. On the server, under the phone's peer:

```ini
[Peer]
PublicKey = <phone public key>
PresharedKey = <the key from wg genpsk>
AllowedIPs = 10.0.0.2/32
```

And on the phone, under the server's peer, the same `PresharedKey` line. If the keys don't match, the handshake fails without saying why. If a peer stops connecting, check this first.

Apply it without dropping other peers:

```bash
sudo wg syncconf wg0 <(wg-quick strip wg0)
```

Then run `sudo wg show`. Each peer with a PSK shows a `preshared key: (hidden)` line.

For the phone, the easiest way to get the key across is to make a new client config with the `PresharedKey` line and import it with the WireGuard app's QR scanner. That way the key goes from your screen to the phone and never over the network.

### On MikroTik (RouterOS 7)

RouterOS has a `preshared-key` property on each WireGuard peer. MikroTik's docs describe it as adding "an additional layer of symmetric-key cryptography... for post-quantum resistance". Following on from my [MikroTik WireGuard setup]({% post_url 2026-06-25-Setting-Up-WireGuard-VPN-on-MikroTik %}), find the peer's number:

```
/interface wireguard peers print
```

Then set the key (generate it with `wg genpsk` on any Linux machine):

```
/interface wireguard peers set 0 preshared-key="<the key from wg genpsk>"
```

Add the same key to the client's config, as above, and check the peer's `last-handshake` updates.

### If you can't share a key offline

The other option Donenfeld describes: run a post-quantum key exchange **inside** an already working tunnel and put the result in the PSK slot, changing it now and then. That's what [Rosenpass](https://rosenpass.eu/) does for plain WireGuard, and some commercial VPNs do the same in their own apps. For a homelab where you own both ends, a manual PSK is simpler.

## WireGuard v2: what we know

Not much, and Donenfeld is clear about that. From [his post](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html):

- He has "already begun investigating" a v2 protocol.
- It's "not an invitation to 'let's all design it in a mailing list thread'".
- Elliptic-curve crypto "was really in an ergonomic sweet spot, which we'll have to move on from." Post-quantum keys and messages are much bigger, which is hard to fit into WireGuard's very small, simple design.

There are no algorithms, no spec, no timeline, and nothing about whether v2 peers will talk to v1 peers. It will take years to reach the kernel, your distro and RouterOS. That's why the PSK matters: it's the part you can do now with the WireGuard you already have.

## Which one applies to you

![Decision: do you use Tailscale? Yes: update every device to 1.106 or later and check for hybrid-pq. No: add a preshared key to each WireGuard peer, using wg genpsk on Linux or preshared-key on MikroTik](/static/img/pq-vpn-decision.svg){: width="1000" height="415"}

## The rest of your homelab

- **SSH:** OpenSSH has used a hybrid post-quantum key exchange by default [since 9.0](https://www.openssh.org/pq.html), and switched to `mlkem768x25519-sha256` in 10.0 (April 2025). OpenSSH 10.1 prints a warning when a connection falls back to a classical exchange. If you see `WARNING: connection is not using a post-quantum key exchange algorithm`, the server on the other end needs updating.
- **HTTPS certificates:** key exchange in TLS is already hybrid in modern browsers. The certificate signatures are still classical. Let's Encrypt has [announced plans](https://letsencrypt.org/2026/12/03/crypto-algorithms.html) for post-quantum certificates and is aiming for early February 2027, without a firm date. Nothing to do yet. See also [the move to 64-day certificates]({% post_url 2026-10-21-lets-encrypt-64-day-certificates %}).

The VPN is worth the five minutes because it's the one piece that sits in front of everything else. And if you're still exposing apps with port forwards instead, this week's [exploited self-hosted apps]({% post_url 2026-12-06-hfs-typo3-openemr-exploited-self-hosted-apps %}) are a good reason to move them behind it.

## Sources

- [Jason Donenfeld: Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html) (WireGuard mailing list, 2 December 2026)
- [Tailscale: post-quantum key exchange](https://tailscale.com/blog/pqc-key-exchange) (3 December 2026)
- [Tailscale docs: Post-quantum cryptography](https://tailscale.com/docs/concepts/post-quantum-cryptography)
- [Tailscale changelog](https://tailscale.com/changelog)
- [Linuxiac: WireGuard v2 in the works with post-quantum cryptography](https://linuxiac.com/wireguard-v2-in-the-works-with-post-quantum-cryptography/)
- [MikroTik docs: WireGuard](https://help.mikrotik.com/docs/spaces/ROS/pages/69664792/WireGuard)
- [OpenSSH: Post-quantum cryptography](https://www.openssh.org/pq.html)
- [Ars Technica: NSA advises immediate transition to quantum-safe crypto](https://arstechnica.com/security/2026/12/nsa-advises-immediate-transition-to-quantum-safe-crypto-what-you-should-know/)
