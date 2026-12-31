import csv, json, os, sys
# Run from anywhere: the website lives inside the AEGIX monorepo checkout.
R=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
rows=[r for r in csv.reader(open(R+"/iso-profile/live-overlay/root/aegix-programs.csv")) if r and len(r)>=2]
fill={"asciiquarium":"draws an animated aquarium in the terminal","astroterm":"shows a live star map in the terminal","bluez":"is the Bluetooth stack","bluez-runit":"is the runit service for Bluetooth","bluez-utils":"provides bluetoothctl for pairing from the terminal","btop":"is a resource monitor with graphs","chafa":"renders images as terminal graphics (file previews)","cmatrix":"is the falling-code screensaver","cups":"is the printing system","cups-filters":"converts documents for printers","cups-runit":"is the runit service for printing","figlet":"prints large ASCII-art text","highlight":"syntax-highlights code in file previews","jq":"slices and queries JSON on the command line","lolcat":"colors terminal output in rainbows","lsof":"lists open files and the processes holding them","neovim":"is the main editor (Neovim)"}

# Hotkeys: hand-kept, grouped by task, mirrored from dwm's config.h. A third
# field of 1 marks a binding whose program a fresh install does not have.
K=[
 ["Windows and layouts",[["Super+Enter","Terminal (st)"],["Super+Q","Close window"],["Super+J / K","Focus next / previous window"],["Super+Shift+J / K","Move window down / up the stack"],["Super+H / L","Shrink / grow the master area"],["Super+Space","Make the focused window master"],["Super+Shift+Space","Float or unfloat window"],["Super+F","Fullscreen"],["Super+T / Shift+T","Tile / bottom-stack layout"],["Super+Y / Shift+Y","Spiral / dwindle layout"],["Super+U / Shift+U","Deck / monocle layout"],["Super+I / Shift+I","Centered master / centered floating"],["Super+O / Shift+O","More / fewer master windows"],["Super+A / Shift+A","Toggle gaps / reset gaps"],["Super+Z / X","Wider / narrower gaps"],["Super+S","Sticky window (on every tag)"],["Super+B","Hide or show the bar"]]],
 ["Tags and monitors",[["Super+1 to 9","Go to tag"],["Super+Shift+1 to 9","Send window to tag"],["Super+0","View all tags"],["Super+Tab","Previous tag"],["Super+G / ;","Tag to the left / right"],["Super+Shift+G / ;","Move window one tag left / right"],["Super+Left / Right","Focus other monitor"],["Super+Shift+Left / Right","Send window to other monitor"]]],
 ["Launch",[["Super+D","Run any program (dmenu)"],["Super+M","Aegix master menu"],["Super+W","Browser (Brave)"],["Super+Shift+W","Wi-Fi menu"],["Super+Shift+D","Passwords (pass)"],["Super+E","Mail (neomutt)"],["Super+Shift+E","Address book"],["Super+N","Notes (Neovim wiki)"],["Super+Shift+N","RSS (newsboat)"],["Super+Shift+Enter","Scratchpad terminal"],["Super+'","Scratchpad calculator"],["Super+R","Notes and reminders (remember)"],["Super+Shift+R","Files (lf)"],["Super+Shift+L","Listen to the highlighted text (ear)"],["Super+C","Pause / continue reading aloud"],["Super+/","Find a Claude session (claude-find)"]]],
 ["Text input",[["Super+`","Emoji picker"],["Super+Shift+`","Special characters, searchable by name"],["Super+Insert","Paste a snippet"],["Super+Shift+Insert","Save a snippet"],["Super+Shift+Delete","Delete a snippet"]]],
 ["Media and volume",[["Super+- / =","Volume down / up 5%"],["Super+Shift+- / =","Volume down / up 15%"],["Super+Shift+M","Mute"],["Super+P","Play / pause music"],["Super+Shift+P","Pause music and all videos"],["Super+, / .","Previous / next track"],["Super+[ / ]","Seek back / forward 10 s"]]],
 ["Capture",[["Print","Screenshot menu"],["Shift+Print","Screenshot a selection to ~/Pictures/Screenshots"],["Super+Print","Record screen, audio or webcam"],["Super+Delete","Stop recording"],["Super+Scroll Lock","Show keystrokes (screenkey)",1]]],
 ["System and function keys",[["Super+Backspace","System menu: lock, sleep, reboot, shut down"],["Super+F1","Aegix guide (PDF)"],["Super+F2","Aegix tutorial videos (coming soon)"],["Super+F3","Display layouts"],["Super+F4","Audio mixer"],["Super+F5","Reload colors and fonts"],["Super+F9 / F10","Mount / unmount drives"],["Super+F11","Webcam view"],["Super+F12","Re-apply key remaps"]]]]
cat={
"Window manager and desktop":"dwm dwmblocks dmenu st xorg-server xorg-xinit xorg-xrandr xorg-xsetroot xorg-xprop xorg-xwininfo xorg-xbacklight xorg-setxkbmap xorg-xrdb xorg-xset xorg-xinput xclip xdotool xwallpaper xcompmgr arandr autorandr xdg-user-dirs inotify-tools unclutter slock xcape maim capitaine-cursors brightnessctl python-pywal16 gtk-theme-arc-gruvbox-git python-qdarkstyle",
"Aegix tools":"remember ear ttt tdu",
"Shell and editors":"zsh zsh-completions zsh-fast-syntax-highlighting-git neovim vim fzf bat glow highlight",
"Files and drives":"lf-git pcmanfm gvfs ueberzug atool unzip exfatprogs dosfstools ntfs-3g simple-mtpfs rsync",
"Audio and music":"pipewire wireplumber pipewire-pulse pipewire-alsa rtkit pulsemixer alsa-utils mpd mpc ncmpcpp sound-theme-freedesktop",
"Video, images and documents":"mpv sxiv ffmpeg ffmpegthumbnailer yt-dlp mediainfo zathura zathura-pdf-mupdf poppler chafa",
"Notifications and launchers":"dunst libnotify rofi yad screenkey",
"Web, mail and news":"brave-bin lynx newsboat mutt-wizard-git abook wget socat task-spooler",
"Passwords and encryption":"gnome-keyring pass pass-otp gocryptfs polkit",
"AI":"claude-desktop-aegix-bin claude-find",
"Developer tools":"git jq lsof htop btop man-db bc moreutils",
"System services and hardware":"networkmanager networkmanager-runit openssh openssh-runit elogind elogind-runit openntpd openntpd-runit cronie cronie-runit dbus bluez bluez-runit bluez-utils blueman cups cups-filters cups-runit artix-archlinux-support vulkan-radeon mesa-utils",
"Fonts":"ttf-linux-libertine ttf-font-awesome ttf-dejavu noto-fonts noto-fonts-emoji",
"Terminal toys":"asciiquarium astroterm cbonsai cmatrix durdraw figlet lolcat espeak-ng"}
where={}
for c,names in cat.items():
  for n in names.split(): where.setdefault(n,c)
progs=[];miss=[]
for tag,name,*rest in rows:
  desc=(rest[0] if rest else "").strip()
  src={"A":"AUR","G":"source"}.get(tag.strip(),"repo")
  if name.startswith("http"): name=name.rstrip("/").split("/")[-1].removesuffix(".git")
  desc=desc or fill.get(name,"")
  if name in fill and name=="neovim": desc=fill[name]
  c=where.get(name)
  if not c: miss.append(name); c="Other"
  if not desc: miss.append("NODESC:"+name)
  progs.append({"n":name,"d":desc,"s":src,"c":c})
S={
"Status bar blocks":{"sb-battery":"battery level, and an unmissable alarm (popup, sound, red screen flash) at 5% while discharging","sb-bluetooth":"Bluetooth status; click opens the Bluetooth manager","sb-clock":"date and time with a clock-face icon","sb-cpu":"CPU temperature; click lists the top CPU users","sb-cpubars":"CPU load per core as small bars","sb-disk":"free space on a disk","sb-doppler":"opens a Doppler radar map for your area","sb-forecast":"today's rain chance and low and high temperatures","sb-help-icon":"clickable help menu; middle click restarts dwm","sb-internet":"Wi-Fi signal strength or wired status","sb-iplocate":"your public IP's country","sb-kbselect":"keyboard layout switcher","sb-mailbox":"unread mail count, with a spinner while syncing","sb-memory":"memory used and total; click lists the top memory users","sb-menu":"opens the Aegix master menu from the bar","sb-moonphase":"the current moon phase","sb-mpdup":"keeps the music block in sync with mpd","sb-music":"the song mpd is playing","sb-nettraf":"network traffic received and sent","sb-news":"unread RSS items in newsboat","sb-pacpackages":"number of packages with updates waiting","sb-popupgrade":"runs a full system upgrade in a terminal from the bar","sb-price":"price of a cryptocurrency","sb-tasks":"number of queued and running task-spooler jobs","sb-utc":"UTC clock with sun and moon info on click","sb-volume":"volume, or muted","fm-status":"unread futureme messages (an envelope with a count)"},
"Menus and launchers":{"dmenu-master":"the Aegix master menu: every tool in one clickable rofi list","sysact":"lock, log out, sleep, reboot and shut down","displaymenu":"pick a monitor layout","wifimenu":"connect to Wi-Fi","shotmenu":"screenshot menu: full screen, window or selection","dmenurecord":"record the screen, audio or webcam","dmenuunicode":"emoji picker with recent favorites","special-char-menu":"special characters picker, searchable by name and tags (243 characters)","snippets-menu":"paste a saved text snippet","add-snippet-dmenu":"save a new text snippet","remove-snippet-dmenu":"delete a saved snippet","dmenu-tz-switcher":"switch the system time zone","dmenuhandler":"choose what to open a link or file with","dmenumount":"mount a drive or phone from a menu","dmenumountcifs":"mount a NAS share from a menu","dmenuumount":"unmount a drive from a menu","dmenupass":"graphical sudo password prompt (SUDO_ASKPASS)","passmenu-secure":"copy a password from pass, cleared from the clipboard afterwards","rofi-fonts":"change the interface font size","rofi-scaling":"change HiDPI scaling","maimpick":"screenshot picker bound to Shift+Print"},
"Display, input and look":{"touchpad":"turns the touchpad on or off (also on the touchpad key)","aegix-dpi":"detects screen DPI and scales X11 apps to match","aegix-display-autodetect":"detects connected monitors and applies a layout","setbg":"set the wallpaper (and matching colors with pywal)","set-cursor":"switch cursor theme and size","fix-cursor":"un-sticks a cursor left in text-selection mode","remaps":"Caps Lock becomes Super (Escape when tapped), faster key repeat"},
"Files, drives and media":{"mounter":"mount USB drives and Android phones, encrypted or not","fm-delete-permanently":"the file manager's Delete permanently action (asks first)","unmounter":"unmount USB drives and phones","lfub":"lf file manager with image previews","rotdir":"opens images in sxiv starting from the chosen one","rushes":"review a folder of raw footage as a thumbnail grid","vidgrid":"old name for rushes, kept so habits keep working","wav2mp3":"convert audio to high-quality MP3","booksplit":"split an audiobook or album into tagged tracks by timecodes","tag":"set audio file tags (artist, title, album)","slider":"turn images and timecodes into a video slideshow","noisereduce":"remove background noise from a video's audio","audio-switch-usb":"move all audio to a USB interface","check-usb-audio":"check whether a USB audio interface is detected","start-audio":"restart the PipeWire audio stack","pauseallmpv":"pause every running mpv","hyphenate-downloads-watch":"watches download folders and renames files with hyphens","mdcopy":"copy a file's contents to the clipboard"},
"Documents and writing":{"compiler":"build the current document: LaTeX, groff, Markdown and more","opout":"open a document's compiled output (usually the PDF)","texclear":"clean up LaTeX build files","getbib":"fetch a BibTeX citation for a PDF from its DOI","getcomproot":"finds the root file of a multi-file LaTeX or groff document","fitter-happier":"reads text aloud in a vintage robot voice"},
"Network, web and VPN":{"vpn":"OpenConnect VPN with single sign-on, with a session log","vpn-keepalive":"keeps a VPN from idling out by touching a host inside it","linkhandler":"open a link in the right program (images, video, audio, browser)","brave":"starts Brave with X11 tweaks for faster startup","qndl":"queue a download with a notification when done","queueandnotify":"podcast downloads for newsboat","podentr":"watches the newsboat queue and downloads new episodes","rssadd":"add an RSS feed to newsboat",},
"Passwords and keys":{"passgen":"generate a random password","otp":"get a one-time code, or add a TOTP secret to pass","gpg-parser":"summary of your GPG secret keys","ssh-parser":"summary of your SSH keys"},
"Time and focus":{"timer":"simple countdown timer in the terminal","pomodoro":"Pomodoro countdown timer","psqueal":"make and enter a folder named for today's date"},
"Terminal helpers":{"stt":"st with tabs (tabbed)","sd":"new terminal in the same folder as the active window","snippets":"pick a saved snippet in the terminal","add-snippet":"save a snippet from the terminal","remove-snippet":"delete a snippet from the terminal","special-chars":"pick a special character in the terminal, with names","getkeys":"show the key bindings of a program","shortcuts":"builds the shell and lf folder shortcuts from your bookmark lists","env":"puts ~/.local/bin on your PATH","ifinstalled":"used by other scripts to check an optional program is installed","tutorialvids":"watch dwm and tool tutorial videos without a browser"},
"AppImages":{"aegix-appimage":"adds an AppImage to the app menu with its name and icon"},
"Fun":{"theotokos":"a centered ASCII icon card for the terminal","unix":"ASCII art of the Unix greats","ascii-aegix":"placeholder (prints a greeting)"}}
sdesc={};scat={}
for c,m in S.items():
  for k,v in m.items(): sdesc[k]=v; scat[k]=c
shipped=sorted(os.listdir(R+"/iso-profile/live-overlay/etc/skel/.local/bin"))
scripts=[];smiss=[]
for f in shipped:
  if os.path.isdir(R+"/iso-profile/live-overlay/etc/skel/.local/bin/"+f): continue
  if f not in sdesc: smiss.append(f); continue
  scripts.append({"n":f,"d":sdesc[f],"c":scat[f]})
extra=[k for k in sdesc if k not in shipped]
print("programs",len(progs),"unmapped",miss,file=sys.stderr)
print("scripts",len(scripts),"of",len([f for f in shipped if not os.path.isdir(R+'/iso-profile/live-overlay/etc/skel/.local/bin/'+f)]),"missing desc",smiss,"described-but-not-shipped",extra,file=sys.stderr)
json.dump({"hotkeys":K,"programs":progs,"scripts":scripts,"pcats":list(cat)+["Other"],"scats":list(S)},open(sys.argv[1],"w"),separators=(",",":"),ensure_ascii=False)
