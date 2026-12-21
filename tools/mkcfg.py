import os, json
base = r"C:\OpenCode\MyChitChat"
bs = chr(92)
files = []
def add(local, dest):
    files.append({"local": os.path.join(base, local), "dest": dest, "overwrite": True})
for dll in ["MyChitChat.dll", "nJim.dll", "agsXMPP.dll", "nJim.dll.config"]:
    add("MyChitChat/bin/Release/" + dll, "%Plugins%" + bs + "Windows" + bs + dll)
add("MyChitChat/Language/MyChitChat/de.xml", "%Language%" + bs + "MyChitChat" + bs + "de.xml")
for skin, sub in [("DefaultWide", "MyChitChat/Skin/DefaultWide"), ("Titan", "skin/Titan")]:
    for root, dirs, names in os.walk(os.path.join(base, sub)):
        for n in names:
            p = os.path.join(root, n)
            rel = os.path.relpath(p, os.path.join(base, sub))
            add(os.path.relpath(p, base), "%Skin%" + bs + skin + bs + rel)
cfg = {"name": "MyChitChat", "id": "c3b83028-a08b-464c-8e0f-119c72291b78", "version": [1, 0, 0, 999],
       "author": "Anthrax / nubuntu; 1.39 port by gheitmann", "homepage": "https://github.com/gheitmann/MyChitChat",
       "forum_page": "https://forum.team-mediaportal.com/threads/upcoming-mychitchat-jabber-im-plugin-muc-irc-aim-gg-gtalk-icq-msn-qq-sms-email-83953/",
       "description": "MyChitChat XMPP/Jabber IM client for MediaPortal 1.39",
       "release_date": "2026-12-21T00:00:00", "files": files}
os.makedirs(os.path.join(base, "packaging"), exist_ok=True)
open(os.path.join(base, "packaging", "mpe1.json"), "w", encoding="utf-8").write(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")
print("files", len(files))
