---
title: Troubleshooting
author: Timothy Beach
authorURL: "https://github.com/timbeach"
date: 2024-01-01
description: >
  What to do if your installation fails.
categories: [installation]
tags: [docs]
weight: 90
---

## When an install fails

A box on the screen names the step that stopped and shows the last lines of the
log. It offers three ways on: **Try again**, **View log** and **Command line**.

### Steps 1 to 3: the base system

Try again goes back to the summary with all your answers kept. Change something
if you need to, then choose Install. The disk is prepared from the start again,
and you confirm that before anything is erased.

### Step 4: the desktop

The base system is already installed, so nothing is erased. Try again carries on
where it stopped and skips the programs that are done.

If the desktop works but some programs are missing, the last choice is **Finish
without the rest**. You can install those programs later.

### If the internet drops

The installer waits a moment, then opens the Wi-Fi list. Once you are back
online it carries on by itself. With a network cable, plug it in and choose
Check again.

## Reading the log

In the log view, use the arrow keys to scroll. Press Tab and then Enter to go
back.

From the command line of the live USB:

``` shell
less /root/aegix-install.log
```

That copy is gone when the computer turns off. An install that reaches its end
keeps these on the new system:

``` shell
sudo less /var/log/aegix-install.log    # the whole install
sudo less /root/barbs-errors.log        # programs that could not be installed
```

## Common causes

- **The disk is still in use by an earlier try.** Restart the computer from the
  USB stick and start again.
- **The disks changed.** A disk was plugged in or removed after you chose one.
  Choose it again. Leave only the disk you want to install on and the USB stick
  connected.
- **A program could not be installed.** This is usually a problem with that one
  package. Install it later with `yay -S <package-name>`.

## Asking for help

Open an issue on [GitHub](https://github.com/AegixLinux/aegixlinux/issues) with
the step that failed and the end of the log. Read it through first: it contains
your username, your computer's name and details of your disks.
