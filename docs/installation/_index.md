---
title: Installation
author: Timothy Beach
authorURL: "https://github.com/timbeach"
description: Install Aegix Linux
categories: [installation]
tags: [docs]
weight: 20
---

## Create a bootable USB

Download the [**Aegix Linux ISO**](https://github.com/AegixLinux/aegixlinux/releases/latest)
(about 1.7 GB). It boots on both UEFI and legacy BIOS machines. On some
hardware you will need to disable Secure Boot first.

Verify the download before you write it, so you know it arrived intact:

``` shell
sha256sum aegix-20261223-x86_64.iso
```

``` shell
c62eff132f06f150f8904195c63b1050b36c19aef6a3145d67356ccd38618919  aegix-20261223-x86_64.iso
```

Then write it to a USB stick. On Linux:

``` shell
sudo dd if=aegix-20261223-x86_64.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

Replace `/dev/sdX` with your USB device, and check it twice with `lsblk`:
`dd` will overwrite whatever you point it at without asking. On Windows or
macOS, [Rufus](https://rufus.ie/en/) and [Ventoy](https://www.ventoy.net/en/index.html)
both work and are free and open source.

## Boot from the USB

Once you've created the bootable USB, you'll need to boot from it. This will vary depending on your computer, but you'll need to press a key (usually F12 or F2) during boot to access the boot menu. From there, you can select the USB drive and boot from it.

## Install Aegix Linux

### Start the installer

The Aegix live session logs you in automatically and shows a Welcome box.
Press Enter on **Start**. If you chose **Command line** instead, start the
installer any time with:

``` shell
sh install.sh
```

### Keyboard and internet

The installer first asks for your keyboard layout and lets you test a few
keys, so your passwords are typed the way you expect.

A network cable works with no setup. Without one, the installer lists the
Wi-Fi networks it can see: pick yours and type its password. The installed
system remembers that network, so it is online the first time it starts. A
company network that asks for a username needs `nmtui` instead.

The installer downloads the base system and the desktop packages while it
runs, so a working connection is required.

There is a copy of these instructions at `/root/README.md` on the live system,
in case the welcome text scrolls away.

### Follow the prompts

The installer script will walk you through the installation process.

Be sure to select the right disk / block device to install to. If you're not sure which one to select, you can use `lsblk` to list the block devices and their sizes. Selecting the wrong block device could result in data loss. You have been warned. Act accordingly. The Aegix Linux Project is not responsible for any data loss. Be sure to back up your data before installing Aegix Linux.

