import os,html,sys,json,shutil
E=html.escape
I={ # lucide-style paths, 24 box
'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>','clock':'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>','refresh':'<path d="M21 12a9 9 0 0 1-15.5 6.3L3 16"/><path d="M3 12a9 9 0 0 1 15.5-6.3L21 8"/><path d="M21 3v5h-5M3 21v-5h5"/>','car':'<path d="M5 17h14M6 17l-1-5 2-5h10l2 5-1 5"/><circle cx="8" cy="17" r="1.5"/><circle cx="16" cy="17" r="1.5"/>','lock':'<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>','moon':'<path d="M20 14.5A8 8 0 1 1 9.5 4 6.5 6.5 0 0 0 20 14.5z"/>',
'sidebar':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M15 4v16"/>','cursor':'<path d="M5 3l14 7-6 2-2 6z"/>','cols':'<rect x="3" y="4" width="8" height="16" rx="1.5"/><rect x="13" y="4" width="8" height="16" rx="1.5"/>','kbd':'<rect x="2" y="6" width="20" height="12" rx="2"/><path d="M6 10h.01M10 10h.01M14 10h.01M18 10h.01M7 14h10"/>','play':'<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/>','spark':'<path d="M12 3l2 5 5 2-5 2-2 5-2-5-5-2 5-2z"/>',
'pin':'<path d="M12 21s7-6 7-12a7 7 0 0 0-14 0c0 6 7 12 7 12z"/><circle cx="12" cy="9" r="2.5"/>','chip':'<rect x="6" y="6" width="12" height="12" rx="2"/><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4"/>','layers':'<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>','phone':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M11 18h2"/>',
'sd':'<path d="M6 3h8l4 4v14H6z"/><path d="M10 7v3M13 7v3"/>','bus':'<path d="M3 8h18M3 16h18M7 4v16M17 4v16"/>','nav':'<path d="M3 11l18-8-8 18-2-8z"/>','gauge':'<path d="M4 18a8 8 0 1 1 16 0"/><path d="M12 18l4-6"/>','code':'<path d="M8 8l-5 4 5 4M16 8l5 4-5 4M14 5l-4 14"/>',
'term':'<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M7 9l3 3-3 3M12 15h5"/>','type':'<path d="M4 7V4h16v3M9 20h6M12 4v16"/>','key':'<circle cx="8" cy="15" r="4"/><path d="M11 12l9-9M16 7l3 3"/>','folder':'<path d="M3 6a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>','download':'<path d="M12 3v12M7 10l5 5 5-5M4 21h16"/>',
'db':'<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v14c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 12c0 1.7 3.6 3 8 3s8-1.3 8-3"/>','pulse':'<path d="M3 12h4l3-8 4 16 3-8h4"/>','box':'<path d="M21 8l-9-5-9 5v8l9 5 9-5z"/><path d="M3 8l9 5 9-5M12 13v8"/>','shield':'<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/>','display':'<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>','zoom':'<circle cx="11" cy="11" r="7"/><path d="M21 21l-5-5M8 11h6M11 8v6"/>','sun':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/>','wifi':'<path d="M2 9a15 15 0 0 1 20 0M5 13a10 10 0 0 1 14 0M8.5 16.5a5 5 0 0 1 7 0M12 20h.01"/>','heart':'<path d="M12 21s-8-5-8-11a4.5 4.5 0 0 1 8-2.5A4.5 4.5 0 0 1 20 10c0 6-8 11-8 11z"/>'}
def ic(n,s=22):return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[n]}</svg>'
GH='<svg width="19" height="19" viewBox="0 0 16 16" fill="currentColor" aria-hidden="true"><path d="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17.55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-.48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2.82a7.6 7.6 0 0 1 4 0c1.53-1.04 2.2-.82 2.2-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46.55.38A8.01 8.01 0 0 0 16 8c0-4.42-3.58-8-8-8z"/></svg>'
def term(title,lines):return f'<div class="term m-term"><div class="tb"><i></i><i></i><i></i><span>{title}</span></div><pre>{lines}<span class="cur"></span></pre></div>'
def shot(src,url,ar):return f'<div class="frame"><div class="tb"><i></i><i></i><i></i><span>{url}</span></div><img src="{src}" alt="Screenshot" width="1280" height="800" style="--ar:{ar}"></div>'
def phone(body,cls=''):return f'<div class="phone">{body}</div>'

def S(n,s=14):return ic(n,s)
def cyd_mock():
    t=lambda i,n,a,b:f'<div class="ct"><span class="ci">{ic(i,20)}</span><b>{n}</b><small>{a}</small><small>{b}</small></div>'
    return ('<div class="cyd"><div class="pcb"><div class="lcd"><div class="lh"><b>launcher</b><span>SD card ok</span></div>'
      '<div class="cg">'+t('bus','comm','UART','CAN · I2C')+t('nav','nav','BLE','map view')+t('gauge','sysmon','CPU · RAM','GPU · disk')+'</div>'
      '<div class="lf"><span>/sd/fw</span><span>3 tools</span></div></div>'
      '<div class="side"><span class="usbc"></span><span class="sdslot"></span><span class="rb b1">BOOT</span><span class="rb b2">RST</span><span class="led"></span></div>'
      '<span class="chip">ESP32</span></div></div>')
def nemo_mock():
    fo=lambda n,sel='':f'<div class="nf{sel}"><svg viewBox="0 0 48 40" width="100%"><path d="M3 8a3 3 0 0 1 3-3h13l4 5h19a3 3 0 0 1 3 3v21a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z" fill="#7ea160"/><path d="M3 15h42v19a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3z" fill="#9cc07a"/></svg><span>{n}</span></div>'
    fi=lambda n,e:f'<div class="nf"><svg viewBox="0 0 48 40" width="100%"><path d="M12 3h17l8 8v26H12z" fill="#fff" stroke="#b5b8bd" stroke-width="1.5"/><path d="M29 3v8h8" fill="#e4e6e9" stroke="#b5b8bd" stroke-width="1.5"/><text x="24.5" y="30" text-anchor="middle" font-size="8" font-weight="700" fill="#6b6f76" font-family="Inter,sans-serif">{e}</text></svg><span>{n}</span></div>'
    side=lambda n,c='':f'<li class="{c}">{n}</li>'
    menu=[('Open',''),('Open in New Tab',''),('Open in New Window',''),('SSH','Open SSH Terminal Here'),('Open in Terminal',''),('-',''),('Cut',''),('Copy',''),('Rename...',''),('-',''),('Move to Trash','')]
    mi=''.join('<hr>' if a=='-' else (f'<li class="on">{ic("term",13)}Open SSH Terminal Here</li>' if a=='SSH' else f'<li>{a}</li>') for a,b in menu)
    return ('<div class="nemo"><div class="nt"><span class="nb">&#8592;</span><span class="nb">&#8594;</span><div class="path"><b>user@host</b><i>&#9656;</i><b>projects</b></div><span class="ns">'+ic('zoom',13)+'</span></div>'
      '<div class="nbody"><ul class="nside"><li class="h">Places</li>'+side('Home')+side('Desktop')+side('Documents')+side('Downloads')+'<li class="h">Network</li>'+side('host','sel')+'</ul>'
      '<div class="ncont">'+fo('app',' sel')+fo('docs')+fo('scripts')+fo('tests')+fi('README.md','MD')+fi('deploy.sh','SH')+fi('Makefile','MK')+fi('.env.example','ENV')
      +'<ul class="nmenu">'+mi+'</ul></div></div><div class="nst"><span>&ldquo;app&rdquo; selected (folder)</span><span>sftp://user@host</span></div></div>')
def flow(items):
    return '<ol class="flow">'+''.join(f'<li><span class="fn">{i+1}</span><div><b>{a}</b><small>{b}</small></div></li>' for i,(a,b) in enumerate(items))+'</ol>'
def tagflow():
    node=lambda i,a,b:f'<div class="nd"><span class="ni">{ic(i,26)}</span><b>{a}</b><small>{b}</small></div>'
    arr='<span class="ar"><svg width="24" height="14" viewBox="0 0 34 14" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><path d="M1 7h30M26 2l5 5-5 5"/></svg></span>'
    return '<div class="tflow">'+node('chip','ESP32 tag','broadcasts over Bluetooth LE')+arr+node('phone','Nearby Apple devices','relay the location')+arr+node('display','OpenHaystack app','shows last reported location')+'</div>'
def toggles():
    return ('<div class="setm"><div class="crumb">Settings <i>&#9656;</i> Termux <i>&#9656;</i> Terminal I/O</div>'
      '<div class="pref"><div><b>Vietnamese / Gboard input</b><small>Experimental. Lets Gboard compose accents correctly.</small></div><span class="tg"></span></div>'
      '<div class="pref off"><div><b>Default state</b><small>Off, so upstream behaviour is unchanged.</small></div><span class="tg o"></span></div></div>')
def castmock():
    return ('<div class="cast"><div class="phone"><div class="pb"><span>A+</span><span>A-</span><span class="st">stop</span></div><span class="g">~ $</span> htop<br><span class="d">input stays on the phone</span></div>'
      '<div class="mon"><div class="mb"><span class="g">~ $</span> htop</div><div class="bars"><i style="--w:72%"></i><i style="--w:41%"></i><i style="--w:88%"></i><i style="--w:23%"></i></div><span class="d">native-resolution grid on the external display</span><br><span class="g">~ $</span> <span class="cur"></span></div></div>')
def dterm_home():
    host=lambda n,u,on:f'<li><span class="dot{" on" if on else ""}"></span><div><b>{n}</b><small>{u}</small></div><span class="go">{ic("term",18)}</span></li>'
    key=lambda t:f'<span>{t}</span>'
    return ('<div class="dt"><div class="dh"><img src="img/dterm-icon.png" alt="" width="30" height="30"><b>DTerm</b><span class="pill">3 hosts</span></div>'
      '<div class="dsec">Hosts</div><ul class="dl">'+host('build-box','dev@192.168.1.20',1)+host('pi-lab','pi@10.0.0.8',1)+host('laptop','dat@laptop.local',0)+'</ul>'
      '<div class="dsec">amux sessions on build-box</div><div class="dch"><span><b>main</b> 3 windows</span><span><b>deploy</b> 1 window</span></div>'
      '<div class="dkeys">'+key('ESC')+key('TAB')+key('CTRL')+key('&#8593;')+key('&#8595;')+'</div></div>')
def dterm_files():
    row=lambda i,n,m,c='':f'<li class="{c}">{ic(i,20)}<b>{n}</b><small>{m}</small></li>'
    return ('<div class="dt df"><div class="dtabs"><span>Local</span><span>DTerm home</span><span class="on">build-box</span></div>'
      '<div class="dpath">build-box:/home/dev/app/build</div><ul class="dl fl">'+row('folder','outputs','folder')+row('folder','logs','folder')+row('download','app-debug.apk','24 MB','sel')+row('code','build.sh','2 KB')+'</ul>'
      '<div class="dact"><span class="b1">Download</span><span class="b2">Install APK</span></div></div>')
def hlsec(h,flip,vis):
    bl=''.join(f'<li>{ic("spark",16)}<span>{E(b)}</span></li>' for b in h['pts'])
    return (f'<section class="block hl{" flip" if flip else ""}" id="highlight"><div class="wrap"><div class="hv">{vis}</div><div class="ht"><span class="k">{E(h["k"])}</span><h2>{E(h["t"])}</h2><p>{E(h["p"])}</p><ul>{bl}</ul></div></div></section>')
def dev(src,ar):return f'<div class="dev"><img src="{src}" alt="Screenshot" style="--ar:{ar}"></div>'
P=[]
P.append(dict(repo='tracuuphatnguoi',name='Traffic fine reminder',letter='T',acc=('#15803d','#4ade80'),tag='Chrome extension',
 h1='Never forget to check your <em>traffic fines</em>',
 lede='Chrome extension that reminds you to check Vietnamese traffic-fine (phạt nguội) records on a daily schedule.',
 chips=['Chrome MV3','JavaScript','Playwright'],links=[('Releases','releases')],vis=shot('img/tracuuphatnguoi.png','chrome-extension://tracuuphatnguoi','16/10'),
 feats=[('clock','Daily background check','One automatic lookup per vehicle per day, checked when Chrome starts and when you open the popup or manager page.'),('refresh','Manual retry','Check now, check all and retry buttons are never rate-limited; errors are not auto-retried.'),('car','Multiple vehicles','Choose the exact vehicle type per plate; vehicles, results and history are kept across schema upgrades.'),('lock','Local storage','Data stays on your machine. Vietnamese UI, no build step or dependencies needed to run.'),('moon','Light and dark','Popup, manager page and donate page follow the system theme.'),('code','Tested','Unit tests run with npm test; Playwright is used for browser checks.')],
 itit='Install unpacked',idesc='No store listing needed: load the repo folder as an unpacked extension.',
 code='<span class="c"># 1. open chrome://extensions and enable Developer mode</span>\n<span class="c"># 2. Load unpacked, then select the repo folder (contains manifest.json)</span>\ngit clone https://github.com/datphanhuu99/tracuuphatnguoi\n\n<span class="c"># tests</span>\nnpm ci &amp;&amp; npm test',
 hero_cmd='git clone https://github.com/datphanhuu99/tracuuphatnguoi',note='The lookup source (VNeTraffic.org) is reference only. The UI is in Vietnamese.'))
P.append(dict(repo='sidetranslate',name='SideTranslate',letter='S',acc=('#6d4ae0','#a78bfa'),tag='Chrome &amp; Edge extension',
 h1='Select text. <em>Read it</em> translated.',
 lede='Sidebar translator for Chrome and Edge: selection popup, bilingual pages and bilingual YouTube subtitles.',
 chips=['Chrome MV3','Edge','JavaScript','Gemini'],links=[('Releases','releases')],vis=shot('img/sidetranslate.jpg','sidetranslate','16/10'),
 feats=[('sidebar','Left or right sidebar','Translate text in a side panel with tabs for translation, subtitles and saved words.'),('cursor','Selection popup','Highlight text on any page to translate it in place.'),('cols','Bilingual page translation','Alt+P translates the whole page side by side with the original.'),('kbd','Input translation','Alt+T translates the text box you are typing in; Ctrl+Z undoes it.'),('play','YouTube bilingual subtitles','Captions are grouped into paragraphs with the current line highlighted.'),('spark','Engines','Free Google Translate, the browser Translator API, or Gemini on demand.')],
 itit='Install',idesc='Download a release zip, or load from source.',
 code='<span class="c"># download sidetranslate-x.y.z.zip from Releases and unzip, then:</span>\n<span class="c"># chrome://extensions -&gt; Developer mode -&gt; Load unpacked</span>\n\n<span class="c"># or from source</span>\ngit clone https://github.com/datphanhuu99/sidetranslate\n\n<span class="c"># shortcuts: Alt+S sidebar, Alt+P page, Alt+T input</span>',
 hero_cmd='git clone https://github.com/datphanhuu99/sidetranslate',note=''))
P.append(dict(repo='openhaystack-esp32',name='OpenHaystack ESP32',letter='O',acc=('#0a62d6','#60a5fa'),tag='Fork of OpenHaystack',
 h1='Build your own <em>Find My</em> tracker',
 lede='Fork of OpenHaystack: build your own Find My network trackers, including firmware for ESP32 boards.',
 chips=['ESP32','Bluetooth LE','Apple Find My','Fork'],links=[],vis=shot('img/openhaystack.png','OpenHaystack (upstream app)','1402/808'),
 feats=[('pin','Find My trackers','Create accessories that Apple\'s Find My network can locate, with no cellular modem on the tag.'),('chip','ESP32 firmware','Firmware for ESP32-WROOM and ESP32-WROVER, deployed with a Python 3 script.'),('layers','Other targets','Upstream also ships micro:bit v1 and Linux HCI firmware.'),('phone','macOS app and mobile','Upstream OpenHaystack Mac app and the OpenHaystack Mobile app are included in the repository.')],
 itit='Get started',idesc='Clone the repo and follow the firmware README.',
 code='git clone https://github.com/datphanhuu99/openhaystack-esp32\ncd openhaystack-esp32/Firmware/ESP32\n<span class="c"># see the README in that folder for the deploy script</span>',
 hero_cmd='git clone https://github.com/datphanhuu99/openhaystack-esp32',note='Based on OpenHaystack by the Secure Mobile Networking Lab, TU Darmstadt. See the upstream README for the disclaimer and license.'))
tile=lambda i,t,s:f'<div class="t">{ic(i,18)}{t}<small>{s}</small></div>'
P.append(dict(repo='cyd-tools',name='cyd-tools',letter='C',acc=('#d9380f','#fb8a63'),tag='ESP32-2432S028R',
 h1='One tiny board, a whole <em>toolbox</em>',
 lede='Launcher and debug tools (UART, CAN, I2C, slcan) for the CYD ESP32-2432S028R board.',
 chips=['ESP32','ESP-IDF','LVGL','CAN'],links=[],
 vis='<div class="stage tight">'+cyd_mock()+'</div>',
 feats=[('sd','SD-card launcher','A factory app that picks a tool from the SD card and flashes it to ota_0, skipping reflash when the SHA256 matches.'),('bus','comm tool','UART, CAN (TWAI) and I2C scan, usable as a PC bridge / slcan.'),('nav','nav tool','BLE navigation screen with a heading-up map from the phone.'),('gauge','sysmon tool','Linux system stats (CPU, temperature, RAM, GPU, network, disk) over USB, fed by scripts/sysmon-host.py.'),('layers','Layered components','cyd_bsp, cyd_sys, cyd_ui (LVGL 8.3), cyd_fwstore and cyd_link with one-way dependencies.'),('code','Write your own tool','Copy tools/comm and call cyd_init() to get NVS, SD, config, log, display and touch.')],
 itit='Get started',idesc='An ESP-IDF project with a launcher and three tools.',
 code='git clone https://github.com/datphanhuu99/cyd-tools\n<span class="c"># ESP-IDF project: see README.md for build steps per tool</span>\n<span class="c"># launcher/, tools/comm, tools/nav, tools/sysmon</span>',
 hero_cmd='git clone https://github.com/datphanhuu99/cyd-tools',note=''))
P.append(dict(repo='termux-app',name='DTerm',letter='D',acc=('#2563eb','#7ea8ff'),tag='Fork of Termux',
 h1='Your remote machines, in your <em>pocket</em>',
 lede='DTerm is an Android terminal for working with remote machines from a phone or tablet. A fork of Termux with its own package, so it installs next to the official app.',
 chips=['Android','Java','SSH','Fork'],links=[],
 vis='<div class="stage tight">'+dterm_home()+'</div>',
 feats=[('key','SSH hosts','A saved host list, one-tap connect, key management and adaptive keepalive.'),('layers','amux sessions','List, attach and switch remote multiplexer sessions and windows from the Home screen.'),('folder','File browser across hosts','Browse local storage, the DTerm home and remote hosts over SCP/SFTP; copy, upload and download between them.'),('download','APK install','Install APKs downloaded or built on a remote host straight from the file browser.'),('display','External display','Desktop mode when you cast to an external display, plus Remote Android with adb and scrcpy.'),('kbd','Daily comforts','Extra keys bar, command suggestions, clipboard history, app lock, Vietnamese and English UI.')],
 itit='Build from source',idesc='No store listing or APK download yet. Build it in Docker or with Gradle.',
 code='git clone -b feature/terminal-ux https://github.com/datphanhuu99/termux-app\n<span class="c"># Gradle build, APK lands in app/build/outputs/apk/debug/dterm_*.apk</span>\n./gradlew assembleDebug\n\n<span class="c"># or in Docker: see docs/docker-build.md</span>',
 hero_cmd='git clone -b feature/terminal-ux https://github.com/datphanhuu99/termux-app',note='DTerm lives on the feature/terminal-ux branch for now; main still tracks upstream Termux. It uses package com.dterm.app, so it does not share data with Termux. Termux plugin apps such as Termux:API are not compatible. Based on <a href="https://github.com/termux/termux-app">Termux</a> and released under the GPLv3; not affiliated with the Termux project.'))
P.append(dict(repo='super_files',name='super_files',letter='F',acc=('#b45309','#fbbf24'),tag='Fork of Linux Mint Nemo',
 h1='An SSH terminal, one <em>right&#8209;click</em> away',
 lede='Fork of Linux Mint Nemo with an Open SSH Terminal Here action for remote SFTP folders.',
 chips=['Nemo','Linux','GTK','Fork'],links=[],
 vis_old=term('user@host: ~/projects','<span class="d"># right-click an SFTP folder, "Open SSH Terminal Here"</span>\n<span class="g">user@host</span>:<span class="b">~/projects</span>$ pwd\n/home/user/projects\n<span class="g">user@host</span>:<span class="b">~/projects</span>$ ls\napp  docs  README.md\n<span class="g">user@host</span>:<span class="b">~/projects</span>$ '),
 feats=[('term','Open SSH Terminal Here','Right-click an SFTP folder or its background to open a terminal with OpenSSH, already in that remote directory.'),('key','No saved credentials','Uses OpenSSH keys, agent and prompts; it does not reuse the GVfs SFTP password.'),('download','Install without rebuilding','Copy the helper script and two .nemo_action files into your Nemo actions directory.')],
 itit='Install the action',idesc='Three files into your Nemo actions directory.',
 code='mkdir -p ~/.local/share/nemo/actions\ninstall -m 755 files/usr/share/nemo/actions/nemo-ssh-terminal.py ~/.local/share/nemo/actions/\ninstall -m 644 files/usr/share/nemo/actions/ssh-terminal-*.nemo_action ~/.local/share/nemo/actions/',
 hero_cmd='git clone https://github.com/datphanhuu99/super_files',note='Requires ssh, Python 3 with PyGObject and a terminal supported by GIO.'))
P.append(dict(repo='ecu-config-platform',name='ECU Configurator',letter='E',acc=('#0369a1','#38bdf8'),tag='Web platform',
 h1='Configure ECUs without <em>hardcoded bytes</em>',
 lede='Web platform to configure and monitor ECU boards over UART, with dynamically defined messages.',
 chips=['FastAPI','React','TypeScript','PostgreSQL','Docker'],links=[],
 vis='<div class="stage"><div class="dash"><div class="hd">ECU Configurator<s>live</s></div><div class="bd"><div class="k"><small>TxCommands</small><b>Defined in app</b></div><div class="k"><small>Transport</small><b>UART / WebSocket</b></div></div><div class="rows"><div><span>RxCommand</span><b>telemetry</b></div><div><span>port</span><b>/dev/ttyUSB0</b></div></div></div></div>',
 feats=[('db','Dynamic schemas','Define TxCommands and RxCommands in the app instead of hardcoding byte arrays.'),('pulse','Live telemetry','Watch ECU data over a serial port through a WebSocket dashboard.'),('layers','Stack','FastAPI, Pydantic, SQLModel, Alembic and pyserial backend; React, Vite and TypeScript frontend.'),('box','Docker Compose','Dev and production compose files; nginx serves the SPA and proxies the API.')],
 itit='Run it',idesc='Backend and database in Docker, frontend with Vite.',
 code='git clone https://github.com/datphanhuu99/ecu-config-platform\ncd ecu-config-platform &amp;&amp; cp .env.example .env\ndocker compose up -d --build\ncd frontend &amp;&amp; npm run dev <span class="c"># http://localhost:5173, API docs on :8000/docs</span>',
 hero_cmd='git clone https://github.com/datphanhuu99/ecu-config-platform',note='On Linux the backend container sees /dev/ttyUSB*. On Windows or macOS run the backend on the host.'))
P.append(dict(repo='super_terminal',name='super_terminal',letter='S',acc=('#a21caf','#e879f9'),tag='Fork of Termux',
 h1='Your terminal, on the <em>big screen</em>',
 lede='Termux-based Android terminal that can cast a session to an external display.',
 chips=['Android','Java','Termux','Fork'],links=[],
 vis='<div class="stage"><div class="cast"><div class="phone"><span style="color:#e879f9">A+ A- ■ stop</span>\n<br><span style="color:#4ade80">~ $</span> htop</div><div class="mon"><span style="color:#4ade80">~ $</span> htop<br><span style="color:#7b7e89">native-resolution grid on the external display</span><br><span style="color:#4ade80">~ $</span> <span class="cur" style="width:7px;height:13px"></span></div></div></div>',
 feats=[('display','Cast to display','Cast the terminal session to a USB-C/HDMI or simulated secondary display from the drawer or context menu.'),('layers','Native-resolution grid','The external display sets the terminal columns and rows; the phone auto-fits the whole grid and stays the input device.'),('zoom','Text size controls','A top status bar on the phone has text-size and stop controls while casting.')],
 itit='Get started',idesc='Build it, then test with a simulated display.',
 code='git clone https://github.com/datphanhuu99/super_terminal\n<span class="c"># build instructions: docs/building.md</span>\n<span class="c"># test with Developer options -&gt; Simulate secondary displays</span>',
 hero_cmd='git clone https://github.com/datphanhuu99/super_terminal',note='Wired output needs a device with USB-C DisplayPort Alt Mode. Fork of Termux.'))
P.append(dict(repo='qkit',name='QKit',letter='Q',acc=('#4f5fe0','#a5b0ff'),tag='Linux tray app',
 h1='Your Linux tray, with <em>focus and a screenshot editor</em>',
 lede='QKit puts a Pomodoro timer, a screenshot editor and laptop controls in your Linux system tray. Rust and GTK4, made for Ubuntu 22.04 and newer.',
 chips=['Rust','GTK4','Linux','Ubuntu','MIT'],links=[('Releases','releases')],
 vis=shot('img/qkit-overview.png','QKit','980/660'),
 feats=[('clock','Pomodoro timer','25-minute focus sessions with automatic breaks, 15 minutes after every fourth one. Pause, resume or skip from the tray menu.'),('display','Full-screen break','A calm break screen with a circular countdown. Snooze for 5 minutes or press Esc to start focusing again.'),('layers','Screenshot editor','Capture through the desktop portal, then crop, draw, add arrows and boxes, cover or blur an area.'),('lock','Cover for secrets','Cover hides details for good; blur can stay readable, and the editor says so right in the toolbar.'),('gauge','Machine stats','CPU, RAM, temperature, GPU, fan and battery on one overview page, updated every second.'),('chip','MSI laptop controls','Fan curves, battery charge limit and performance mode through a small root helper. Hidden on other machines.'),('globe','English and Vietnamese','English by default, switch to Vietnamese in Settings.'),('kbd','Keyboard friendly','Hover a tool to see its shortcut. Ctrl+C copies, Ctrl+S saves, Ctrl+Z and Ctrl+Y undo and redo.')],
 itit='Install',idesc='Add the signed apt repository once, then apt install and apt upgrade.',
 code='<span class="c"># Ubuntu 22.04 or newer: add the signed apt repository once</span>\nsudo install -d -m 755 /etc/apt/keyrings\ncurl -fsSL https://datphanhuu99.github.io/qkit/apt/qkit-archive-keyring.gpg | sudo tee /etc/apt/keyrings/qkit.gpg &gt;/dev/null\nsudo tee /etc/apt/sources.list.d/qkit.sources &gt;/dev/null &lt;&lt;\'EOT\'\nTypes: deb\nURIs: https://datphanhuu99.github.io/qkit/apt\nSuites: stable\nComponents: main\nArchitectures: amd64\nSigned-By: /etc/apt/keyrings/qkit.gpg\nEOT\nsudo apt update &amp;&amp; sudo apt install qkit\n\n<span class="c"># or build from source</span>\nsudo apt-get install build-essential pkg-config libgtk-4-dev python3\ngit clone https://github.com/datphanhuu99/qkit &amp;&amp; cd qkit\npython3 scripts/install.py',
 hero_cmd='git clone https://github.com/datphanhuu99/qkit',note='On GNOME, enable the AppIndicator extension to see the tray icon. Without a tray, QKit opens a window instead.'))
T=r'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light dark">
<script>try{var t=localStorage.getItem('theme');if(t!=='light'&&t!=='dark')t=matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light';document.documentElement.dataset.theme=t}catch(e){}</script>
<title>%NAME% | Phan Huu Dat</title>
<meta name="description" content="%DESC%">
<meta property="og:title" content="%NAME%"><meta property="og:description" content="%DESC%">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap">
<link rel="stylesheet" href="style.css">
<style>:root{--acc-l:%AL%;--acc-d:%AD%}</style>
</head>
<body>
<header class="top"><div class="wrap"><nav>
<a class="brand" href="#"><b>%L%</b><span>%NAME%</span></a>
<div class="nav-r">
<a class="hm" href="#features">Features</a><a class="hm" href="#install">%ITIT%</a>
<a class="ico" href="%GH%" aria-label="%NAME% on GitHub" title="GitHub">%GHI%</a>
<button class="ico theme" type="button" aria-label="Switch theme"><svg class="moon" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 14.5A8 8 0 1 1 9.5 4 6.5 6.5 0 0 0 20 14.5z"/></svg><svg class="sun" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5L19 19M5 19l1.5-1.5M17.5 6.5L19 5"/></svg></button>
<a class="btn sm" href="#install">%ITIT%</a>
</div></nav></div></header>
<main>
<div class="glow"></div>
<div class="wrap hero">
<div>
<span class="eyebrow"><i></i>%TAG%</span>
<h1>%H1%</h1>
<p class="lede">%LEDE%</p>
<div class="cta"><a class="btn" href="%GH%">%GHI% View on GitHub</a>%SEC%</div>
<div class="bar"><code>%HC%</code><button class="copy" type="button" data-copy="%HC%">Copy</button></div>
<ul class="tags">%CHIPS%</ul>
</div>
<div class="visual">%VIS%</div>
</div>
%BODY%<section class="block" id="install"><div class="wrap">
<div class="sh"><span class="k">Quick start</span><h2>%ITIT%</h2><p>%IDESC%</p></div>
<div class="term%WC%"><div class="tb"><i></i><i></i><i></i><span style="margin-left:auto"></span><button class="copy" type="button" data-copy="#">Copy</button></div><pre>%CODE%</pre></div>
%NOTE%
</div></section>
<section class="final"><div class="wrap"><b class="logo">%L%</b><h2>Get %NAME%</h2><p>Open source on GitHub. Issues and ideas are welcome.</p><div class="cta"><a class="btn" href="%GH%">%GHI% View on GitHub</a><a class="btn ghost" href="#install">%ITIT%</a>%REL%</div></div></section>
</main>
<footer><div class="wrap"><span>Open source by <a href="https://datphanhuu99.github.io/portfolio/">Phan Huu Dat</a></span><span><a href="https://datphanhuu99.github.io/portfolio/#open-source">More projects</a> · <a href="%GH%">GitHub</a></span></div></footer>
<script src="site.js"></script>
</body>
</html>'''
X=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'extra.json')))
def stage(img,cls="",ar="9/19"):return f'<div class="stage tight"><img class="real {cls}" src="{img}" alt="Screenshot" style="--ar:{ar}"></div>'
out=sys.argv[1]
PI=0
for p in P:
    gh=f'https://github.com/datphanhuu99/{p["repo"]}'
    sec=''.join(f'<a class="btn ghost" href="{gh}/{u}">{n}</a>' for n,u in p['links']) or '<a class="btn ghost" href="#install">%ITIT%</a>'
    r={'NAME':E(p['name']),'DESC':E(p['lede']),'AL':p['acc'][0],'AD':p['acc'][1],'L':p['letter'],'GH':gh,'GHI':GH,'TAG':p['tag'],'H1':p['h1'],'LEDE':E(p['lede']),'SEC':sec,
     'HC':E(p['hero_cmd']),'CHIPS':''.join(f'<li>{E(c)}</li>' for c in p['chips']),'VIS':p.get('vis',p.get('vis_old','')),'TWO':' two' if p.get('two') else '',
     'FEATS':''.join(f'<li class="card"><div class="ic">{ic(i)}</div><h3>{E(t)}</h3><p>{E(d)}</p></li>' for i,t,d in p['feats']),
     'ITIT':p['itit'],'IDESC':p['idesc'],'CODE':p['code'],'NOTE':f'<p class="note">{p["note"]}</p>' if p['note'] else '','REPO':p['repo'],'WC':''}
    x=X[p['repo']];n=len(p['feats'])
    steps=''.join(f'<li><span class="n">{i+1}</span><h3>{E(t)}</h3><p>{E(d)}</p></li>' for i,(t,d) in enumerate(x['steps']))
    how=f'<section class="block" id="how"><div class="wrap"><div class="sh"><span class="k">How it works</span><h2>Three steps</h2></div><ol class="steps">{steps}</ol></div></section>'
    shots=''
    if x.get('row'):
        shots='<section class="block" id="screens"><div class="wrap"><div class="sh"><span class="k">Screenshots</span><h2>See it in action</h2></div><div class="row'+(' one' if len(x['row'])==2 and x.get('one') else '')+'">'+''.join(f'<figure><img src="img/{f}" alt="{E(c)}" loading="lazy"><figcaption>{E(c)}</figcaption></figure>' for f,c in x['row'])+'</div></div></section>'
    fcls=x.get('fcls','');ftxt=r['FEATS']
    feat=f'<section class="block" id="features"><div class="wrap">\n<div class="sh"><span class="k">Features</span><h2>What it does</h2></div>\n<ul class="grid c{"2" if n%3 else "3"}{fcls}">{ftxt}</ul>\n</div></section>\n'
    if x.get('how_cls'):how=how.replace('class="steps"','class="steps '+x['how_cls']+'"')
    r.update(HOW=how,SHOTS=shots,COLS='2' if n%3 else '3',REL=f'<a class="btn ghost" href="{gh}/releases">Releases</a>' if x.get('rel') else '')
    if x.get('wrapc'):r['WC']=' wrapc'
    if x.get('hero'):r['VIS']=eval(x['hero'])
    r['HL']=hlsec(x['hl'],PI%2==1,eval(x['hlvis'])) if x.get('hl') else ''
    parts={'FEAT':feat,'HL':r['HL'],'HOW':how,'SHOTS':shots}
    r['BODY']=''.join(parts[k] for k in x.get('order','FEAT,HL,HOW,SHOTS').split(','))
    PI+=1
    for f in x.get('imgs',[]):
        os.makedirs(d0:=os.path.join(out,p['repo'],'img'),exist_ok=True);shutil.copy(os.path.join(os.path.dirname(os.path.abspath(__file__)),'img',f),d0)
    h=T
    for _ in range(2):
        for k,v in r.items():h=h.replace('%'+k+'%',v)
    d=os.path.join(out,p['repo']);h=h.replace('<span class="mono"></span>','')
    open(d+'/index.html','w').write(h)
    for f in('style.css','site.js'):open(f'{d}/{f}','w').write(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),f)).read())
