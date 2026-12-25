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
sha256sum aegix-20261224-x86_64.iso
```

``` shell
88f6bb839a5dab2c7f603756c756e884268022d383cf8562af3786016dd4f366  aegix-20261224-x86_64.iso
```

Then write it to a USB stick. On Linux:

``` shell
sudo dd if=aegix-20261224-x86_64.iso of=/dev/sdX bs=4M status=progress oflag=sync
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

### Your choices

The installer then asks, one screen at a time:

1. **Where to install.** Pick the disk from a list that says what each one is
   and what is on it, for example "Internal drive, 512 GB, has Windows on it".
   The USB stick you started from is never offered.
2. **Your username.**
3. **One password** for logging in, for admin tasks, and to unlock your
   encrypted disk each time the computer starts. Aegix always encrypts the
   disk. You can choose separate passwords under **Change something**.
4. **A name for the computer** and your **time zone**.

A summary screen then shows every choice, with two buttons: **Install** and
**Change something**. Nothing is erased until you confirm **Erase and
install**, and that last question names the disk once more.

After the disk password, a new Aegix opens your desktop by itself; the disk
password is what protects the computer. If you would rather log in as well,
choose **Change something**, then "What happens when the computer starts".

Everything on the disk you choose is erased. Back up anything you want to keep
before you start. The Aegix Linux Project is not responsible for any data
loss.

### While it installs

The screen shows which of four steps is running. The last step, setting up
your desktop, is the longest; it shows tips for your first day while it
works. If a step fails, a box says which one, and the details are in
`/root/aegix-install.log`.

### When it finishes

The last screen says "Aegix Linux is installed!". Press Enter and the computer
turns off. When it is fully off, unplug the USB stick, then turn the computer
back on. It asks for your disk password, then your desktop opens.
