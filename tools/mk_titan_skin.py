import os, re, shutil
base = r"C:\OpenCode\MyChitChat"
src = os.path.join(base, "MyChitChat", "Skin", "DefaultWide")
dst = os.path.join(base, "skin", "Titan")
if os.path.exists(dst):
    shutil.rmtree(dst)
shutil.copytree(os.path.join(src, "Media"), os.path.join(dst, "Media"))
for name in ["MyChitChat_Main.xml", "MyChitChat_Chat.xml", "properties.xml"]:
    text = open(os.path.join(src, name), encoding="utf-8-sig").read()
    if name != "properties.xml":
        def scale(m):
            return "%s%d%s" % (m.group(1), int(round(int(m.group(2)) * 1.5)), m.group(3))
        text = re.sub(r"(<(?:posX|posY|width|height)>)(\d+)(</(?:posX|posY|width|height)>)", scale, text)
    open(os.path.join(dst, name), "w", encoding="utf-8").write(text)
print("Titan skin files:", sorted(os.listdir(dst)))
