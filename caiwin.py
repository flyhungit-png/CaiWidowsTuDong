# -*- coding: utf-8 -*-
import ctypes, json, os, re, shutil, subprocess, sys, threading, traceback, uuid
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

LOGO = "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"
BG, G, DG = "#F1FBF5", "#0F8F68", "#0B4F3A"
QUICK = '''<?xml version="1.0" encoding="utf-8"?>
<unattend xmlns="urn:schemas-microsoft-com:unattend" xmlns:wcm="http://schemas.microsoft.com/WMIConfig/2002/State">
<settings pass="specialize"><component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS">
<ComputerName>TH-__RAND__</ComputerName>
</component></settings>
<settings pass="oobeSystem"><component name="Microsoft-Windows-International-Core" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS">
<InputLocale>0409:00000409</InputLocale><SystemLocale>en-US</SystemLocale><UILanguage>en-US</UILanguage><UserLocale>vi-VN</UserLocale>
</component><component name="Microsoft-Windows-Shell-Setup" processorArchitecture="amd64" publicKeyToken="31bf3856ad364e35" language="neutral" versionScope="nonSxS">
<OOBE><HideEULAPage>true</HideEULAPage><HideOnlineAccountScreens>true</HideOnlineAccountScreens><HideWirelessSetupInOOBE>true</HideWirelessSetupInOOBE><ProtectYourPC>3</ProtectYourPC></OOBE>
<TimeZone>SE Asia Standard Time</TimeZone>
<AutoLogon><Enabled>true</Enabled><Username>Admin</Username><Password><Value></Value><PlainText>true</PlainText></Password><LogonCount>1</LogonCount></AutoLogon>
<UserAccounts><LocalAccounts><LocalAccount wcm:action="add"><Name>Admin</Name><Group>Administrators</Group><Password><Value></Value><PlainText>true</PlainText></Password></LocalAccount></LocalAccounts></UserAccounts>
</component></settings></unattend>'''
STARTNET = r'''@echo off
wpeinit
set SRC=
set DST=
for %%d in (C D E F G H I J K L M N O P Q R S T U V W Y Z) do (
 if exist %%d:\AutoWin\__ID__.src set SRC=%%d:
 if exist %%d:\__ID__.dst set DST=%%d:
)
if not defined SRC goto fail
if not defined DST goto fail
format %DST% /fs:ntfs /q /y /v:Windows || goto fail
dism /Apply-Image /ImageFile:%SRC%\AutoWin\install__EXT__ /Index:__IDX__ /ApplyDir:%DST%\ || goto fail
dir /s /b %SRC%\AutoWin\drivers\*.inf >nul 2>&1 && dism /Image:%DST%\ /Add-Driver /Driver:%SRC%\AutoWin\drivers /Recurse
if exist %SRC%\AutoWin\unattend.xml (
 mkdir %DST%\Windows\Panther
 copy /y %SRC%\AutoWin\unattend.xml %DST%\Windows\Panther\unattend.xml
)
bcdboot %DST%\Windows || goto fail
wpeutil reboot
exit
:fail
echo LOI! Chup man hinh nay lai. Go exit de khoi dong lai.
cmd
'''

def run(args):
    p = subprocess.run(args, capture_output=True, stdin=subprocess.DEVNULL, creationflags=0x08000000)
    out = (p.stdout + p.stderr).decode("utf-8", "replace").strip()
    if p.returncode:
        raise RuntimeError(out or "Lệnh lỗi: " + args[0])
    return out

def ps(cmd):
    head = "$ErrorActionPreference='Stop';$ProgressPreference='SilentlyContinue';[Console]::OutputEncoding=[Text.Encoding]::UTF8;"
    return run(["powershell", "-NoProfile", "-Command", head + cmd])

def cpu():
    try:
        import winreg
        k = winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"HARDWARE\DESCRIPTION\System\CentralProcessor\0")
        return winreg.QueryValueEx(k, "ProcessorNameString")[0].strip()
    except OSError:
        return "?"

def q(s):
    return "'" + str(s).replace("'", "''") + "'"

class App:
    def __init__(s, r):
        s.r, s.parts, s.img, s.xml, s.busy = r, [], None, None, False
        r.title("Cài Windows Tự Động (Không cần USB)")
        r.configure(bg=BG)
        st = ttk.Style(); st.theme_use("clam")
        st.configure(".", background="white", foreground=DG, font=("Segoe UI", 10))
        st.configure("TButton", background=G, foreground="white", padding=6)
        st.map("TButton", background=[("active", DG)])
        st.configure("TLabelframe.Label", foreground=G, font=("Segoe UI", 11, "bold"))
        uefi = ctypes.c_int()
        ctypes.windll.kernel32.GetFirmwareType(ctypes.byref(uefi))
        s.uefi = uefi.value == 2
        s.header(r)
        def title(num, text):
            head = tk.Frame(r, bg=BG)
            dot = tk.Canvas(head, width=24, height=24, bg=BG, highlightthickness=0)
            dot.create_oval(2, 2, 22, 22, outline=DG, width=1)
            dot.create_text(12, 12, text=num, fill=DG, font=("Segoe UI", 9, "bold"))
            dot.pack(side="left")
            tk.Label(head, text=" " + text, bg=BG, fg=DG, font=("Segoe UI", 11, "bold")).pack(side="left")
            return head
        def box(t):
            num, text = t.split(". ", 1)
            f = ttk.LabelFrame(r, labelwidget=title(num, text), padding=8); f.pack(fill="x", padx=12, pady=5); return f
        s.info, s.fmt, s.sel = tk.StringVar(), tk.BooleanVar(value=True), None
        f = box("1. Nguồn cài đặt (File ISO / WIM / ESD lưu trên ổ cứng)")
        s.iso = tk.StringVar()
        ttk.Entry(f, textvariable=s.iso, state="readonly", width=48).pack(side="left", fill="x", expand=True)
        ttk.Button(f, text="Chọn file ISO...", command=s.pick).pack(side="left", padx=6)
        s.ed = ttk.Combobox(f, state="readonly", width=34); s.ed.pack(side="left")
        ttk.Label(f.master, textvariable=s.info, background=BG).pack(anchor="e", padx=14, after=f)
        f = box("2. Phân vùng cài Windows (Sẽ bị format)")
        s.map = tk.Frame(f, bg="white"); s.map.pack(fill="x")
        s.target = tk.StringVar(value="Bấm vào phân vùng muốn cài Windows.")
        ttk.Label(f, textvariable=s.target).pack(anchor="w", pady=4)
        ttk.Checkbutton(f, text="Format sạch phân vùng Windows đích trong WinPE", variable=s.fmt).pack(side="left")
        ttk.Button(f, text="Làm mới ổ đĩa", command=s.load).pack(side="right")
        head = title("3", "Driver phần cứng & Tự động hóa (autounattend.xml)")
        f = ttk.LabelFrame(r, labelwidget=head, padding=8); f.pack(fill="x", padx=12, pady=5)
        f.columnconfigure((0, 1), weight=1, uniform="col")
        s.drv, s.mode, s.vmd = tk.StringVar(value="auto"), tk.StringVar(value="iso"), tk.BooleanVar()

        cards = []
        def panel(col, title, button=None):
            cv = tk.Canvas(f, bg="white", highlightthickness=0, width=100, height=100)
            cv.grid(row=0, column=col, sticky="nsew", padx=4)
            body = ttk.Frame(cv, padding=(8, 4))
            win = cv.create_window(8, 42, window=body, anchor="nw")
            btn = ttk.Button(cv, text=button[0], command=button[1], padding=(8, 1)) if button else None

            def draw(e):
                cv.delete("deco")
                w, h, d = e.width - 2, e.height - 2, 16

                def shape(y2, **kw):
                    pts = [1+d, 1, w-d, 1, w, 1, w, 1+d, w, y2-d, w, y2, w-d, y2,
                           1+d, y2, 1, y2, 1, y2-d, 1, 1+d, 1, 1]
                    cv.create_polygon(pts, smooth=True, tags="deco", **kw)

                shape(h, fill="white", outline="")
                shape(40, fill="#DDF5E8", outline="")
                cv.create_rectangle(1, 20, w, 38, fill="#DDF5E8", outline="", tags="deco")
                shape(h, fill="", outline="#16A37B")
                cv.create_text(12, 20, text=title, anchor="w", fill=DG, font=("Segoe UI", 10, "bold"), tags="deco")
                if btn:
                    cv.delete("btn")
                    cv.create_window(w-8, 20, window=btn, anchor="e", tags="btn")
                    btn.lift()
                cv.itemconfigure(win, width=e.width-16)

            cv.bind("<Configure>", draw)
            cards.append((cv, body))
            return body

        a = panel(0, "Nạp Driver trong quá trình cài đặt")
        b = panel(1, "Cấu hình tự động (autounattend.xml)", ("Xem / Sửa XML", s.editxml))
        for v, t in [("auto", "Sao lưu driver từ Win hiện tại (Khuyên dùng)"), ("dir", "Chọn thư mục driver đã sao lưu (.inf)"), ("none", "Không nạp thêm driver người dùng")]:
            ttk.Radiobutton(a, text=t, value=v, variable=s.drv).pack(anchor="w", pady=2)
        ttk.Checkbutton(a, text="Tự tách & nạp Driver IRST/VMD (Core Ultra)", variable=s.vmd).pack(anchor="w", pady=2)
        for v, t in [("iso", "Mặc định theo bộ ISO"), ("quick", "Mẫu tự động nhanh (Admin, bỏ tài khoản MS)"), ("file", "Nạp file autounattend.xml riêng từ máy:")]:
            ttk.Radiobutton(b, text=t, value=v, variable=s.mode).pack(anchor="w", pady=2)
        row = ttk.Frame(b); row.pack(fill="x", pady=2)
        s.xmlv = tk.StringVar(value="(Chưa chọn file XML riêng)")
        ttk.Button(row, text="Nạp XML...", command=s.loadxml).pack(side="right", padx=(6, 0))
        ttk.Entry(row, textvariable=s.xmlv, state="readonly", width=24).pack(side="left", fill="x", expand=True)
        r.update_idletasks()
        tall = max(body.winfo_reqheight() for _, body in cards) + 52
        wide = max([390] + [body.winfo_reqwidth() + 16 for _, body in cards])
        for cv, _ in cards:
            cv.configure(height=tall, width=wide)
        s.status = tk.StringVar(value="Chọn file ISO để bắt đầu.")
        ttk.Button(r, text="▶  Cài đặt Windows tự động", command=s.start).pack(anchor="e", padx=12, pady=6)
        tk.Label(r, textvariable=s.status, bg=BG, fg=DG, wraplength=760).pack(fill="x", padx=12, pady=(0, 10))
        r.after(200, s.load)

    def header(s, r):
        h = tk.Canvas(r, height=84, bg=BG, highlightthickness=0)
        h.pack(fill="x", padx=12, pady=(8, 2))
        firm = "Máy đang định dạng: " + ("UEFI (GPT)" if s.uefi else "Legacy (không hỗ trợ)")
        chip = "CPU: " + cpu()

        def rounded(x1, y1, x2, y2, rad, **kw):
            pts = [x1+rad, y1, x2-rad, y1, x2, y1, x2, y1+rad, x2, y2-rad, x2, y2,
                   x2-rad, y2, x1+rad, y2, x1, y2, x1, y2-rad, x1, y1+rad, x1, y1]
            return h.create_polygon(pts, smooth=True, **kw)

        def pill(x, text, anchor, color):
            t = h.create_text(x, 58, text=text, anchor=anchor, fill=color, font=("Segoe UI", 9, "bold"))
            x1, y1, x2, y2 = h.bbox(t)
            rounded(x1-10, y1-4, x2+10, y2+4, 11, fill="white", outline="#9FDCC0")
            h.tag_raise(t)

        base = os.path.dirname(sys.executable if getattr(sys, "frozen", False) else os.path.abspath(__file__))
        path = os.path.join(base, "logo.png")
        try:
            img = tk.PhotoImage(file=path) if os.path.exists(path) else tk.PhotoImage(data=LOGO)
        except tk.TclError:
            img = tk.PhotoImage(data=LOGO)
        s.icon = img
        s.logo = img.subsample(max(1, -(-max(img.width(), img.height()) // 36)))
        r.iconphoto(True, img)

        def draw(e):
            h.delete("all")
            rounded(1, 1, e.width-2, 82, 16, fill="#DDF5E8", outline="#16A37B")
            h.create_text(e.width/2, 24, text="Cài Windows Tự Động  •  Không cần USB", fill=DG, font=("Segoe UI", 13, "bold"))
            h.create_image(34, 24, image=s.logo)
            pill(24, firm, "w", DG if s.uefi else "#B3261E")
            pill(e.width-24, chip, "e", DG)

        h.bind("<Configure>", draw)

    def say(s, t):
        s.r.after(0, s.status.set, t)

    def task(s, fn):
        if s.busy:
            return
        s.busy = True
        def work():
            try:
                fn()
            except Exception as e:
                s.say("Lỗi: %s" % e)
                s.r.after(0, messagebox.showerror, "Lỗi", str(e)[-1500:])
            finally:
                s.busy = False
        threading.Thread(target=work, daemon=True).start()

    def load(s):
        def go():
            s.say("Đang đọc ổ đĩa...")
            out = ps("$r=Get-Disk|?{$_.BusType -ne 'USB'}|Sort-Object Number|%{$d=$_;Get-Partition -DiskNumber $d.Number -EA SilentlyContinue|?{$_.IsSystem -or $_.Size -gt 200MB}|%{"
                     "$v=$_|Get-Volume -EA SilentlyContinue;@{d=$d.Number;disk=\"$($d.FriendlyName) ($($d.PartitionStyle))\";l=\"$($_.DriveLetter)\".Trim([char]0);"
                     "n=\"$($v.FileSystemLabel)\";fs=\"$($v.FileSystem)\";s=$_.Size;f=$v.SizeRemaining;boot=[bool]$_.IsSystem}}};ConvertTo-Json @($r)")
            allp = json.loads(out or "[]")
            def show():
                s.parts = [p for p in allp if p["l"] and p["fs"] == "NTFS"]
                s.sel, s.btn, rows = None, {}, {}
                for w in s.map.winfo_children():
                    w.destroy()
                for p in allp:
                    if p["d"] not in rows:
                        row = rows[p["d"]] = tk.Frame(s.map, bg="white"); row.pack(fill="x", pady=3)
                        tk.Label(row, text="Ổ đĩa %s\n%s" % (p["d"], p["disk"][:26]), bg="white", fg=DG, width=26, anchor="w", justify="left").pack(side="left")
                    name = "EFI" + (" [BOOT]" if p["boot"] else "") if p["boot"] else "%s (%s:)" % (p["n"] or "Local Disk", p["l"] or "-")
                    ok = p in s.parts
                    b = tk.Button(rows[p["d"]], text="%s\n%.1f GB • %s" % (name, p["s"]/2**30, p["fs"]), relief="groove",
                                  bg="#DDF5E8" if p["boot"] else "white", fg=DG, state="normal" if ok else "disabled",
                                  command=lambda p=p: s.choose(p))
                    b.pack(side="left", fill="x", expand=True, padx=2)
                    if ok:
                        s.btn[p["l"]] = b
                s.target.set("Bấm vào phân vùng muốn cài Windows.")
                s.status.set("Đã tải danh sách phân vùng.")
            s.r.after(0, show)
        s.task(go)

    def choose(s, p):
        s.sel = p["l"]
        for l, b in s.btn.items():
            b.configure(bg=G if l == s.sel else "white", fg="white" if l == s.sel else DG)
        s.target.set("Đích: Ổ %s — %s: [%.1f GB]  |  Boot EFI: phân vùng [BOOT]" % (p["d"], p["l"], p["s"]/2**30))

    def mount(s, iso):
        return ps("(Mount-DiskImage -ImagePath %s -PassThru|Get-Volume).DriveLetter" % q(iso)) + ":"

    def pick(s):
        path = filedialog.askopenfilename(filetypes=[("ISO / WIM / ESD", "*.iso *.wim *.esd")])
        if not path:
            return
        path = os.path.normpath(path)
        def go():
            s.img = None
            s.say("Đang đọc bộ cài...")
            if path.lower().endswith(".iso"):
                letter = s.mount(path)
                root = letter + "\\sources\\"
                img = next((root + n for n in ("install.wim", "install.esd") if os.path.exists(root + n)), None)
                if not img:
                    raise RuntimeError("ISO không có install.wim / install.esd")
                where = "Đã mount (%s)" % letter
            else:
                img, where = path, "File cài trực tiếp"
            names = json.loads(ps("ConvertTo-Json @(Get-WindowsImage -ImagePath %s|%%{\"$($_.ImageIndex): $($_.ImageName)\"})" % q(img)))
            def show():
                s.img = img; s.iso.set(path); s.ed["values"] = names; s.ed.current(0); s.info.set("%s • %s • %d phiên bản" % (where, os.path.basename(img), len(names))); s.status.set("Đã nạp bộ cài.")
            s.r.after(0, show)
        s.task(go)

    def loadxml(s):
        p = filedialog.askopenfilename(filetypes=[("XML", "*.xml")])
        if p:
            s.xml = p; s.xmlv.set(p); s.mode.set("file")

    def editxml(s):
        if not s.xml:
            s.xml = os.path.join(os.environ["TEMP"], "autounattend.xml")
            with open(s.xml, "w", encoding="utf-8") as f:
                f.write(QUICK)
        s.xmlv.set(s.xml); s.mode.set("file")
        subprocess.Popen(["notepad", s.xml])

    def start(s):
        if s.busy:
            return
        if not s.uefi:
            return messagebox.showerror("Lỗi", "Chỉ hỗ trợ máy UEFI/GPT.")
        if not s.img or not s.sel:
            return messagebox.showwarning("Thiếu", "Hãy chọn file ISO và phân vùng đích.")
        if s.mode.get() == "file" and not s.xml:
            return messagebox.showwarning("Thiếu", "Chưa nạp file XML.")
        t = s.sel
        need = os.path.getsize(s.img) + 6 * 2**30
        src = next((p["l"] for p in s.parts if p["l"] != t and p["f"] > need), None)
        if not src:
            return messagebox.showerror("Thiếu chỗ", "Cần một phân vùng NTFS khác ổ đích, trống hơn %d GB." % (need / 2**30 + 1))
        drvdir = None
        if s.drv.get() == "dir":
            drvdir = filedialog.askdirectory()
            if not drvdir:
                return
        if not messagebox.askyesno("Xác nhận", (("Sẽ xóa toàn bộ dữ liệu trên ổ %s:" if s.fmt.get() else "Không format ổ %s: (thư mục cũ chuyển vào Windows.old).") + "\n\nFile tạm đặt ở ổ %s:. Máy sẽ khởi động lại. Tiếp tục?") % (t, src), icon="warning"):
            return
        opt = (t, src, drvdir, s.iso.get(), s.img, s.ed.get().split(":")[0], s.drv.get(), s.mode.get(), s.xml, s.vmd.get(), s.fmt.get())
        s.task(lambda: s.install(*opt))

    def install(s, t, src, drvdir, iso, img, idx, drv, mode, xml, vmd, fmt):
        for l in (t, src):
            st = ps("if(Get-Command Get-BitLockerVolume -EA SilentlyContinue){\"$((Get-BitLockerVolume '%s:').VolumeStatus)\"}" % l)
            if st and st != "FullyDecrypted":
                raise RuntimeError("Ổ %s: đang bật BitLocker. Sao lưu khóa và giải mã trước." % l)
        isiso = iso.lower().endswith(".iso")
        if not isiso and iso[:1].upper() == t:
            raise RuntimeError("File WIM/ESD không được nằm trên ổ đích.")
        r = s.mount(iso) if isiso else ""
        job, jid, mnt = src + ":\\AutoWin", uuid.uuid4().hex, os.path.join(os.environ["TEMP"], "AutoWinMount")
        shutil.rmtree(job, ignore_errors=True)
        os.makedirs(job + "\\drivers"); os.makedirs(mnt, exist_ok=True)
        ext = os.path.splitext(img)[1]
        s.say("Đang sao chép bộ cài (vài phút)...")
        shutil.copyfile(img, job + "\\install" + ext)
        sdi = r + "\\boot\\boot.sdi" if isiso else os.environ["SystemRoot"] + "\\Boot\\DVD\\EFI\\boot.sdi"
        shutil.copyfile(sdi, job + "\\boot.sdi")
        if drv == "auto":
            s.say("Đang sao lưu driver...")
            ps("Export-WindowsDriver -Online -Destination %s|Out-Null" % q(job + "\\drivers"))
        elif drvdir:
            shutil.copytree(drvdir, job + "\\drivers", dirs_exist_ok=True)
        answer = job + "\\unattend.xml"
        if mode == "quick":
            with open(answer, "w", encoding="utf-8") as f:
                f.write(QUICK)
        elif mode == "file":
            shutil.copyfile(xml, answer)
        elif os.path.exists(r + "\\autounattend.xml"):
            shutil.copyfile(r + "\\autounattend.xml", answer)
        if os.path.exists(answer):
            with open(answer, "rb") as f:
                data = f.read()
            with open(answer, "wb") as f:
                f.write(data.replace(b"__RAND__", uuid.uuid4().hex[:6].upper().encode()))
        s.say("Đang tạo WinPE...")
        wim = job + "\\boot.wim"
        if isiso:
            pe = r + "\\sources\\boot.wim"
        else:
            pe = os.environ["SystemRoot"] + "\\System32\\Recovery\\Winre.wim"
            if not os.path.exists(pe):
                raise RuntimeError("Không lấy được WinRE từ máy này. Hãy dùng file ISO.")
        ps("Export-WindowsImage -SourceImagePath %s -SourceIndex 1 -DestinationImagePath %s|Out-Null" % (q(pe), q(wim)))
        ps("Mount-WindowsImage -ImagePath %s -Index 1 -Path %s|Out-Null" % (q(wim), q(mnt)))
        saved = False
        try:
            ini = mnt + "\\Windows\\System32\\winpeshl.ini"
            if os.path.exists(ini):
                os.remove(ini)
            if vmd:
                ps("Get-WindowsDriver -Online|?{$_.ClassName -in 'SCSIAdapter','HDC'}|%%{Add-WindowsDriver -Path %s -Driver $_.OriginalFileName|Out-Null}" % q(mnt))
            with open(mnt + "\\Windows\\System32\\startnet.cmd", "w", encoding="ascii", newline="\r\n") as f:
                script = STARTNET
                if not fmt:
                    a = script.index("format %DST%"); b = script.index("dism /Apply-Image")
                    keep = "mkdir %DST%\\Windows.old\n" + "".join(
                        'if exist "%%DST%%\\%s" move "%%DST%%\\%s" "%%DST%%\\Windows.old\\" || goto fail\n' % (d, d)
                        for d in ("Windows", "Program Files", "Program Files (x86)", "ProgramData", "Users"))
                    script = script[:a] + keep + script[b:]
                f.write(script.replace("__ID__", jid).replace("__EXT__", ext).replace("__IDX__", idx))
            ps("Dismount-WindowsImage -Path %s -Save|Out-Null" % q(mnt))
            saved = True
        finally:
            if not saved:
                ps("Dismount-WindowsImage -Path %s -Discard|Out-Null" % q(mnt))
        open(job + "\\%s.src" % jid, "w").close()
        open(t + ":\\%s.dst" % jid, "w").close()
        s.say("Đang tạo mục khởi động một lần...")
        bcd = lambda *a: run(["bcdedit"] + list(a))
        try:
            bcd("/create", "{ramdiskoptions}")
        except RuntimeError:
            pass  # đã tồn tại
        bcd("/set", "{ramdiskoptions}", "ramdisksdidevice", "partition=%s:" % src)
        bcd("/set", "{ramdiskoptions}", "ramdisksdipath", "\\AutoWin\\boot.sdi")
        g = re.search(r"\{[0-9a-fA-F-]{36}\}", bcd("/create", "/d", "AutoWin", "/application", "osloader")).group()
        dev = "ramdisk=[%s:]\\AutoWin\\boot.wim,{ramdiskoptions}" % src
        for k, v in [("device", dev), ("osdevice", dev), ("path", "\\windows\\system32\\boot\\winload.efi"),
                     ("systemroot", "\\windows"), ("winpe", "yes"), ("detecthal", "yes")]:
            bcd("/set", g, k, v)
        bcd("/bootsequence", g)
        run(["shutdown", "/r", "/t", "5"])

try:
    if sys.maxsize < 2**32 or sys.version_info < (3, 8):
        raise RuntimeError("Cần Python 64-bit, phiên bản 3.8 trở lên.")
    if not ctypes.windll.shell32.IsUserAnAdmin():
        ctypes.windll.shell32.ShellExecuteW(None, "runas", sys.executable,
            "" if getattr(sys, "frozen", False) else '"%s"' % os.path.abspath(__file__), None, 1)
        sys.exit()
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID("ThanhHung.CaiWin")
    root = tk.Tk()
    App(root)
    root.mainloop()
except Exception:
    ctypes.windll.user32.MessageBoxW(None, traceback.format_exc(), "Lỗi", 16)
