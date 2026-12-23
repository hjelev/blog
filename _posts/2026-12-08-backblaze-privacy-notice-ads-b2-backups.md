---
title: "Backblaze Now 'Sells or Shares' Data for Ads: What It Means for Your B2 Backups"
date: 2026-12-08
categories: [selfhosting, security]
description: "Backblaze's December 2026 privacy notice lists data sold or shared for ads. What it covers, how to opt out, and how to protect your B2 backups."
seo_title: "Backblaze Privacy Notice and Ads: What It Means for B2"
image: /static/img/og/backblaze-privacy-header.png
thumbnail: /static/img/backblaze-privacy-header.svg
card: /static/img/cards/backblaze-privacy-notice-ads-b2-backups.webp
---

![Backblaze's privacy notice now lists data sold or shared for targeted ads; it covers website and account data, and you can opt out](/static/img/backblaze-privacy-header.svg){: width="1000" height="360"}

Backblaze's new [privacy notice](https://www.backblaze.com/privacy), effective **1 December 2026**, says the company has "sold or shared" four kinds of personal information "to advertising networks and analytics providers" for targeted advertising. For a company a lot of homelabs trust with their offsite backups, that went down badly. It led [Self-Host Weekly](https://selfh.st/weekly/2026-12-04/) and set off long threads on Reddit.

![A red Backblaze Storage Pod, open on a bench, with rows of hard drives and three large fans](/static/img/photos/backblaze-storage-pod-red.webp){: width="1600" height="900" loading="lazy"}
*Photo: ChrisDag, [CC BY 2.0](https://commons.wikimedia.org/wiki/File:StoragePod.jpg), via Wikimedia Commons.*

I read the old and new notices side by side. The short version: this is about **tracking on Backblaze's website**, not about the files in your bucket. It's still a real change, and the files part rests partly on Backblaze's word. You can opt out, and you can set your backups up so the question doesn't matter.

> **TL;DR**
> - **What changed:** the notice now says Backblaze sells or shares **identifiers, network activity, commercial information and geolocation** for targeted ads. The April 2026 notice had [nothing like it](#april-vs-december).
> - **Your stored files aren't in that list.** Backblaze says the change covers website and marketing data. The notice also only covers data where Backblaze is the controller. [Details](#does-it-cover-your-files).
> - **Opt out:** use the "Your Privacy Choices" link in the site footer, or turn on **Global Privacy Control** in your browser. [How](#1-opt-out).
> - **Encrypt before upload.** With restic, Kopia or rclone crypt, Backblaze only ever sees ciphertext. [Check yours](#2-make-sure-your-backups-are-encrypted-on-your-side).
> - **Leaving?** [Moving is one rclone or restic command](#3-if-you-want-to-leave).

## What the notice actually says

The new notice has a section called "Notice of Sale and/or Share". It starts with a hedge:

> Our use of tracking technologies may be considered a "sale" or "sharing" of personal information with third parties for cross-context behavioral advertising (e.g., targeted advertising) under applicable state law.

Then it drops the hedge:

> We have sold or shared with third parties for cross-context behavioral advertising (e.g., targeted advertising) the following categories of personal information to advertising networks and analytics providers in the preceding 12 months: Identifiers; Internet or Other Similar Network Activity; Commercial Information; Geolocation Data. We do not sell or share sensitive personal information.

"Sale" and "sharing" are defined terms in US state privacy laws, mainly California's. Under those laws, letting an ad network's pixel or cookie collect data on your website for ad targeting can count as a sale even if no money changes hands. That's very likely what this is: Backblaze runs ads, and its marketing site carries the tags that measure them. Its cookie notice says targeting cookies help Backblaze "and its advertising partners" measure campaigns.

The notice doesn't name the ad networks or analytics providers.

![What Backblaze's notice says is sold or shared for targeted ads: identifiers, network activity, commercial information and geolocation data; and what it says is not: sensitive personal information such as log-in, financial data and precise location, plus the files in your account, which Backblaze says are excluded](/static/img/backblaze-privacy-scope.svg){: width="1000" height="504"}

## April vs December

The [previous notice](https://www.backblaze.com/company/policy/privacy-april-2026), last updated 30 April 2026, had no section on selling or sharing, no targeted advertising language and no opt-out of sale. Its strongest promise was narrower than many people remember:

> Under no circumstances do we rent, trade, or share your address or e-mail address with any other company for their marketing purposes without your consent.

So it's not quite true that Backblaze used to promise never to share data with advertisers. It promised that about your **address and email**. Still, a notice with no mention of ad networks became one that lists four categories sold or shared with them. That's a real change, whatever you think of how the law defines a "sale".

![Backblaze privacy notice, April 2026 vs December 2026: no sale or share section and no ad-network recipients before; four categories sold or shared for targeted ads, advertising networks as recipients, and a Your Privacy Choices and GPC opt-out after](/static/img/backblaze-privacy-compare.svg){: width="1000" height="462"}

## Does it cover your files?

Two things point to "no". One comes from Backblaze and one comes from the notice itself.

**What Backblaze said.** Backblaze told [Ars Technica](https://arstechnica.com/information-technology/2026/11/backblaze-explains-why-its-sharing-customer-information-with-advertisers/) that the disclosures concern website and marketing data, not the contents of files stored for backup or cloud storage. A spokesperson added that call recordings aren't shared with ad partners either, and admitted the table of recipients needs clearer presentation. Self-Host Weekly reports that Backblaze's CEO also said on Reddit that the company doesn't sell customer data. I couldn't load the Ars article or the Reddit thread myself, so treat those as reported.

**What the notice covers.** The notice says it applies "when Backblaze acts as a data controller, meaning Backblaze determines the purposes and methods of processing". For the files in your account, the April notice said Backblaze is the **processor**: you decide what's in the bucket and what happens to it. The four categories in the sold-or-shared list are about **you** as a visitor and customer, not about objects in B2. "Commercial Information" means things like what you bought. "Network activity" means things like what pages you browsed.

What the notice doesn't do is say anywhere, in a sentence, "the files you store are never sold or shared". The company's statement says it. The legal text only implies it. If that difference matters to you, and for backups it reasonably might, the fix is not to rely on either.

## What to do

### 1. Opt out

The notice gives two ways to opt out:

- The **"Your Privacy Choices"** link in the footer of backblaze.com. Do it while logged in. Otherwise, the notice says, the opt-out "will be linked to your browser identifier only".
- **Global Privacy Control.** Backblaze says it honours GPC. Brave, DuckDuckGo and LibreWolf send it by default, and Firefox has a setting for it. The signal is per browser, so set it on each device you use to log in.

Opting out only affects the website tracking. It doesn't change anything about your data in B2, but it's the part the notice is actually about.

### 2. Make sure your backups are encrypted on your side

This is worth doing whatever you think of the notice. If a backup is encrypted before it leaves your machine, the provider has nothing to read, sell, hand over or leak. Most homelab backup tools already work this way. Check that yours does:

| Tool | Encrypts before upload? | How to check |
|---|---|---|
| **restic** | Always | Every repository is encrypted. `restic cat config` asks for the password |
| **Kopia** | Always | Every repository is encrypted |
| **Borg** (via a B2 sync) | If you chose a mode other than `none` | `borg info` shows the encryption mode |
| **Duplicati** | On by default | Check the backup's encryption setting isn't "No encryption" |
| **rclone** | **Only through a `crypt` remote** | `rclone config show` should show `type = crypt` wrapping your b2 remote |
| **B2 sync, Cyberduck, plain `aws s3 sync`** | No | Server-side encryption only. Backblaze holds the keys |

The rclone row catches people out. `rclone sync /data b2:bucket` uploads plain files. You need a `crypt` remote on top of the B2 remote and you need to sync to that. B2's own server-side encryption is good against a stolen disk, but Backblaze holds the keys, so it doesn't help with the question in this post.

Keep the repository password and keys somewhere that isn't the backup, such as a password manager or a printed copy. Client-side encryption with a lost key is the same as no backup.

![Client-side encryption: restic or Kopia encrypts files on your server, only ciphertext travels to B2, and the key never leaves your side, so the provider can't read the files whatever its privacy notice says](/static/img/backblaze-privacy-flow.svg){: width="1000" height="295"}

### 3. If you want to leave

If this was the last straw, moving is not much work. B2 is S3-compatible, and so are most of the alternatives. Some options people use for homelab backups:

- **Hetzner Storage Box.** SFTP, SMB, Borg and restic over SSH. EU-based.
- **Hetzner Object Storage, Wasabi, iDrive e2, Cloudflare R2.** S3-compatible object storage. Check each one's egress and minimum-retention rules before choosing. Cheap storage with expensive restores is a trap.
- **rsync.net.** A plain ZFS filesystem over SSH that works with Borg and restic. It's been around for decades.
- **A box at a friend's or family member's house.** A small machine with a disk running restic's `rest-server` or Garage gives you an offsite copy with no provider policy at all.

I've deliberately left out prices. They change often, and it's worth reading the current pages yourself.

To move an encrypted restic repository, copy it as it is. restic handles the transfer, and the data stays encrypted the whole time:

```bash
restic -r s3:https://new-endpoint/new-bucket init --from-repo b2:old-bucket:restic --copy-chunker-params
restic -r s3:https://new-endpoint/new-bucket copy --from-repo b2:old-bucket:restic
```

`--copy-chunker-params` keeps deduplication working between the two repositories. For anything else, rclone copies bucket to bucket:

```bash
rclone sync b2:old-bucket newremote:new-bucket --progress --checksum
```

If the data was encrypted with an rclone `crypt` remote, copy the underlying bucket like this and reuse the same crypt passwords on the new side. Then run one restore test from the new location **before** deleting anything at Backblaze.

## My take

I'd separate two questions. **Will Backblaze read or sell my backups?** Nothing in the notice says so, the company says no, and with client-side encryption it couldn't anyway. **Do I like a storage company adding ad-network data sharing to its privacy notice?** That's a fair thing to be annoyed about. Opting out and blocking trackers on its site is a reasonable response. So is taking your money elsewhere.

For most homelabs the practical change is small: opt out, confirm that every backup job encrypts on your side, and test a restore. You should be doing the last two anyway. If the data at Backblaze is ciphertext, its privacy notice is about your browsing on its website, nothing more.

## Sources

- Backblaze: [current Privacy Notice](https://www.backblaze.com/privacy) (effective 1 December 2026) and [April 2026 version](https://www.backblaze.com/company/policy/privacy-april-2026)
- Self-Host Weekly: [4 December 2026](https://selfh.st/weekly/2026-12-04/)
- Ars Technica: [Backblaze explains why it's sharing customer information with advertisers](https://arstechnica.com/information-technology/2026/11/backblaze-explains-why-its-sharing-customer-information-with-advertisers/)
- Neoteo: [Backblaze, customer data and ads: what its notice says](https://www.neoteo.com/en/backblaze-customer-data-and-ads-what-its-notice-says)
- restic docs: [Copying snapshots between repositories](https://restic.readthedocs.io/en/stable/045_working_with_repos.html#copying-snapshots-between-repositories)
