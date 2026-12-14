---
title: Kernels and the LTS fallback
author: Timothy Beach
authorURL: "https://github.com/timbeach"
date: 2026-12-14
description: >
  Aegix installs two kernels so a bad kernel update never strands you.
categories: [system]
tags: [docs]
---

Aegix is a rolling release, so the kernel updates often. Almost always that is a non-event. Once in a while a new kernel will not boot on a particular machine, and without a second kernel the fix means a rescue USB stick.

So Aegix installs two:

- `linux`, the current kernel, which boots by default.
- `linux-lts`, the long-term-support kernel, which changes far less often.

Both appear at the top of the boot menu:

```
Aegix Linux, with Linux linux
Aegix Linux, with Linux linux-lts
```

## If an update will not boot

1. Reboot.
2. At the boot menu, press the down arrow once to select the `linux-lts` entry, then Enter.
3. Unlock your disk with your usual passphrase.

You are back in your normal system, on the older, steadier kernel. From there you can wait for the next `linux` update, which usually fixes the problem within days, or report it.

## Installs from before December 2026

ISOs released before December 2026 installed only `linux`. You can add the fallback by hand, but read this first: on those installs the boot loader on disk is often older than the installed `grub` package, and regenerating the boot menu with `grub-mkconfig` alone can leave the system unbootable. Re-run `grub-install` for your disk first, or add a hand-written menu entry instead. A step-by-step chapter for this is planned.

## Keeping it working

Nothing to do. Every update to either kernel rebuilds its own boot image automatically, and the boot menu refers to both kernels by names that never change between versions.
