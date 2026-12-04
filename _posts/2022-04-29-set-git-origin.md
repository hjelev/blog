---
layout: post
title: "Make Git Remember Your GitHub Credentials"
description: "Stop typing your GitHub token on every push: store it with a Git credential helper, or embed it in the remote URL with git remote set-url."
date: 2022-02-08
categories: linux
last_modified_at: 2026-10-21
image: /static/img/og/git-credentials-header.png
thumbnail: /static/img/git-credentials-header.svg
redirect_from:
  - /linux/set-git-origin/
---

![git push asking for a GitHub password and failing, fixed with a credential helper or gh auth login](/static/img/git-credentials-header.svg){: width="1000" height="360"}

GitHub no longer accepts your account password for Git over HTTPS. You need a personal access token, and typing it on every `git push` gets old quickly. Here are three ways to make Git remember it.

![Two GitHub 'social coding' mugs](/static/img/photos/github-mug.webp){: width="1600" height="900" loading="lazy"}
*Photo: Jun OHWADA, [CC BY 2.0](https://commons.wikimedia.org/wiki/File:GitHub_Mug_2011_(5645541784).jpg), via Wikimedia Commons.*

## Option 1: put the token in the remote URL

This is what I used originally. Set this in your `.bashrc` or `.zshrc` file:

```
export username="git-hub-token"
```

Then run the command below to save your credentials:

```
git remote set-url origin https://username:$username@github.com/username/repo-name.git
```

It's quick, but the token ends up in plain text in `.git/config` and has to be set per repository.

## Option 2: Git's credential helper

Let Git store the token after the first successful push:

```
git config --global credential.helper store
```

The next time you push, enter your GitHub username and paste the token as the password. Git saves it to `~/.git-credentials` and won't ask again. That file is plain text too, so keep it private (`chmod 600 ~/.git-credentials`).

If you'd rather keep it only in memory for a while:

```
git config --global credential.helper 'cache --timeout=3600'
```

## Option 3: the GitHub CLI (recommended)

If you have the [GitHub CLI](https://cli.github.com/){:target="_blank"} installed:

```
gh auth login
gh auth setup-git
```

`gh` handles the token for you and configures Git to use it for every GitHub repository.

![Comparison: token in remote URL and credential.helper store keep the token in plain text; cache and the GitHub CLI do not; only the URL method is per repository](/static/img/git-credentials-options.svg){: width="1000" height="416"}

## Check which remote you're using

```
git remote -v
```

If it shows `git@github.com:...`, you're using SSH and none of this applies. See [how to log in with SSH keys]({% post_url 2021-04-15-ssh-without-password %}) instead.
