from __future__ import annotations
import ctypes
import http.server
import json
import os
from pathlib import Path
import sys
import threading
import webbrowser
from typing import Any
import webview
from core.monitor import FoxEngine
from core.portal import BASE_URL
from core.tray import TrayController
MUTEX_NAME = "Global\\Fox_SingleInstance_Mutex_v1"
def _resource_path(rel: str) -> Path:
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / rel
    return Path(__file__).resolve().parent / rel
def _acquire_single_instance() -> int | None:
    pass
    kernel32 = ctypes.windll.kernel32
    handle = kernel32.CreateMutexW(None, False, MUTEX_NAME)
    last_err = kernel32.GetLastError()
    if last_err == 183:
        user32 = ctypes.windll.user32
        hwnd = user32.FindWindowW(None, "Fox")
        if hwnd:
            user32.ShowWindow(hwnd, 9)
            user32.SetForegroundWindow(hwnd)
        return None
    return handle
class DesktopAPI:
    pass
    def __init__(self, engine: FoxEngine, get_window: Any) -> None:
        self.engine = engine
        self._get_window = get_window
    def get_state(self) -> dict[str, Any]:
        return self.engine.get_snapshot()
    def get_logs(self) -> list[dict[str, str]]:
        return self.engine.get_logs()
    def clear_logs(self) -> bool:
        self.engine.clear_logs()
        return True
    def refresh_now(self) -> dict[str, Any]:
        return self.engine.refresh_all(force_portal=True)
    def connect(self, account_id: str | None = None) -> dict[str, Any]:
        return self.engine.connect(account_id=account_id, source="user")
    def disconnect(self) -> dict[str, Any]:
        return self.engine.disconnect_session()
    def resolve_kick(self, confirm: bool, remember_auto: bool = False) -> dict[str, Any]:
        return self.engine.resolve_kick_prompt(confirm=confirm, remember_auto=remember_auto)
    def toggle_warp(self) -> dict[str, Any]:
        return self.engine.toggle_warp()
    def connect_wifi(self, ssid: str | None = None) -> dict[str, Any]:
        return self.engine.connect_wifi_now(ssid=ssid)
    def scan_wifi(self) -> list[str]:
        return self.engine.scan_wifi()
    def scan_modems(self, active_scan: bool = True) -> dict[str, Any]:
        return self.engine.scan_modems(active_scan=active_scan)
    def connect_modem(self, ssid: str, bssid: str, save_preferred: bool = False) -> dict[str, Any]:
        return self.engine.connect_modem(ssid=ssid, bssid=bssid, save_preferred=save_preferred)
    def get_dns_status(self) -> dict[str, Any]:
        return self.engine.get_dns_status()
    def benchmark_dns(self) -> dict[str, Any]:
        return self.engine.benchmark_dns()
    def apply_dns_preset(self, preset_id: str) -> dict[str, Any]:
        return self.engine.apply_dns_preset(preset_id=preset_id)
    def toggle_custom_dns(self, enable: bool) -> dict[str, Any]:
        return self.engine.toggle_custom_dns(enable=enable)
    def see_quota_disable_dns(self) -> dict[str, Any]:
        return self.engine.see_quota_disable_dns()
    def request_admin_relaunch(self) -> dict[str, Any]:
        res = self.engine.request_admin_relaunch()
        if res.get("ok"):
            threading.Timer(0.4, lambda: os._exit(0)).start()
        return res
    def apply_custom_dns(self, primary: str, secondary: str = "") -> dict[str, Any]:
        return self.engine.apply_custom_dns(primary=primary, secondary=secondary)
    def flush_dns(self) -> dict[str, Any]:
        return self.engine.flush_dns()
    def run_ping_suite(self) -> dict[str, Any]:
        return self.engine.run_ping_suite()
    def run_speed_test(self) -> dict[str, Any]:
        return self.engine.run_speed_test()
    def set_auto_logout(self, minutes: int) -> dict[str, Any]:
        return self.engine.set_auto_logout(minutes=minutes)
    def cancel_auto_logout(self) -> dict[str, Any]:
        return self.engine.cancel_auto_logout()
    def open_portal_browser(self) -> bool:
        webbrowser.open(BASE_URL)
        return True
    def add_account(self, label: str, tc: str, password: str, make_active: bool = True) -> dict[str, Any]:
        try:
            acc = self.engine.vault.add_account(label=label, tc=tc, password=password, make_active=make_active)
            self.engine.add_log("info", f"Hesap eklendi: {acc['label']} ({acc['tc_masked']})")
            self.engine._emit("state", self.engine.get_snapshot())
            return {"ok": True, "account": acc}
        except Exception as exc:
            return {"ok": False, "message": str(exc)}
    def update_account(self, account_id: str, label: str = "", tc: str = "", password: str = "") -> dict[str, Any]:
        ok = self.engine.vault.update_account(
            account_id=account_id,
            label=label or None,
            tc=tc or None,
            password=password or None,
        )
        if ok:
            self.engine._emit("state", self.engine.get_snapshot())
        return {"ok": ok}
    def delete_account(self, account_id: str) -> dict[str, Any]:
        ok = self.engine.vault.delete_account(account_id)
        if ok:
            self.engine.add_log("info", "Bir kayıtlı hesap silindi.")
            self.engine._emit("state", self.engine.get_snapshot())
        return {"ok": ok}
    def switch_account(self, account_id: str, auto_connect: bool = True) -> dict[str, Any]:
        if auto_connect:
            return self.engine.switch_account_and_connect(account_id)
        ok = self.engine.vault.set_active_account(account_id)
        self.engine._emit("state", self.engine.get_snapshot())
        return {"ok": ok}
    def discover_legacy(self) -> list[dict[str, str]]:
        return self.engine.vault.discover_legacy_configs()
    def import_legacy(self) -> dict[str, Any]:
        imported = self.engine.vault.import_legacy_configs()
        if imported:
            self.engine.add_log("success", f"Eski yapılandırmadan {len(imported)} hesap şifreli kasaya aktarıldı.")
            self.engine._emit("state", self.engine.get_snapshot())
            return {"ok": True, "count": len(imported), "accounts": imported}
        return {"ok": False, "count": 0, "message": "İçe aktarılacak eski config.ini dosyası bulunamadı."}
    def update_settings(self, patch: dict[str, Any]) -> dict[str, Any]:
        updated = self.engine.update_settings(patch)
        return {"ok": True, "settings": updated}
    def admin_status(self) -> dict[str, Any]:
        return self.engine.vault.admin_status()
    def admin_unlock(self, password: str) -> dict[str, Any]:
        return self.engine.vault.verify_admin(password)
    def admin_lock(self) -> dict[str, Any]:
        return self.engine.vault.lock_admin()
def _window_png(win: Any) -> bytes | None:
    try:
        from ctypes import wintypes
        from PIL import Image
    except Exception:
        return None
    user32 = ctypes.windll.user32
    hwnd = 0
    try:
        hwnd = int(user32.FindWindowW(None, "Fox") or 0)
    except Exception:
        hwnd = 0
    if not hwnd:
        try:
            hwnd = int(win.native)
        except Exception:
            return None
    gdi32 = ctypes.windll.gdi32
    class RECT(ctypes.Structure):
        _fields_ = [("l", ctypes.c_long), ("t", ctypes.c_long), ("r", ctypes.c_long), ("b", ctypes.c_long)]
    rect = RECT()
    if not user32.GetWindowRect(hwnd, ctypes.byref(rect)):
        return None
    w = rect.r - rect.l
    h = rect.b - rect.t
    if w <= 0 or h <= 0:
        return None
    hdc_screen = user32.GetDC(hwnd)
    hdc_mem = gdi32.CreateCompatibleDC(hdc_screen)
    hbmp = gdi32.CreateCompatibleBitmap(hdc_screen, w, h)
    gdi32.SelectObject(hdc_mem, hbmp)
    user32.PrintWindow(hwnd, hdc_mem, 2)
    class BITMAPINFOHEADER(ctypes.Structure):
        _fields_ = [("biSize", wintypes.DWORD), ("biWidth", wintypes.LONG), ("biHeight", wintypes.LONG), ("biPlanes", wintypes.WORD), ("biBitCount", wintypes.WORD), ("biCompression", wintypes.DWORD), ("biSizeImage", wintypes.DWORD), ("biXPelsPerMeter", wintypes.LONG), ("biYPelsPerMeter", wintypes.LONG), ("biClrUsed", wintypes.DWORD), ("biReserved", wintypes.DWORD)]
    class BMI(ctypes.Structure):
        _fields_ = [("bmiHeader", BITMAPINFOHEADER), ("bmiColors", wintypes.DWORD * 3)]
    bmi = BMI()
    bmi.bmiHeader.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bmi.bmiHeader.biWidth = w
    bmi.bmiHeader.biHeight = -h
    bmi.bmiHeader.biPlanes = 1
    bmi.bmiHeader.biBitCount = 32
    buf = ctypes.create_string_buffer(w * h * 4)
    gdi32.GetDIBits(hdc_mem, hbmp, 0, h, buf, ctypes.byref(bmi), 0)
    img = Image.frombuffer("RGBX", (w, h), buf.raw, "raw", "RGBX", 0, 1).convert("RGB")
    gdi32.DeleteObject(hbmp)
    gdi32.DeleteDC(hdc_mem)
    user32.ReleaseDC(hwnd, hdc_screen)
    import io as _io
    out = _io.BytesIO()
    img.save(out, format="PNG")
    return out.getvalue()
def _start_control_server(engine: FoxEngine, window_ref: dict[str, Any]) -> Any:
    import secrets
    from core.vault import APP_DIR
    token = secrets.token_hex(16)
    try:
        APP_DIR.mkdir(parents=True, exist_ok=True)
        (APP_DIR / "control-token.txt").write_text(token, encoding="utf-8")
    except OSError:
        pass
    class Handler(http.server.BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: Any) -> None:
            pass
        def _json(self, obj: Any, code: int = 200) -> None:
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        def _auth(self) -> bool:
            return self.headers.get("X-Fox-Token", "") == token
        def do_GET(self) -> None:
            if not self._auth():
                self._json({"ok": False, "message": "token"}, 401)
                return
            if self.path == "/state":
                self._json(engine.get_snapshot())
            elif self.path == "/screenshot":
                png = _window_png(window_ref.get("win"))
                if png is None:
                    self._json({"ok": False, "message": "pencere yok"}, 404)
                    return
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.send_header("Content-Length", str(len(png)))
                self.end_headers()
                self.wfile.write(png)
            else:
                self._json({"ok": False, "message": "bilinmeyen yol"}, 404)
        def do_POST(self) -> None:
            if not self._auth():
                self._json({"ok": False, "message": "token"}, 401)
                return
            length = int(self.headers.get("Content-Length", "0") or 0)
            raw = self.rfile.read(length) if length else b"{}"
            try:
                data = json.loads(raw.decode("utf-8"))
            except Exception:
                data = {}
            win = window_ref.get("win")
            if self.path == "/eval":
                if win is None:
                    self._json({"ok": False, "message": "pencere yok"}, 404)
                    return
                try:
                    result = win.evaluate_js(str(data.get("js", "")))
                    self._json({"ok": True, "result": result})
                except Exception as exc:
                    self._json({"ok": False, "message": str(exc)}, 500)
            elif self.path == "/admin":
                res = engine.vault.verify_admin(str(data.get("password", "")))
                if res.get("ok") and win is not None:
                    try:
                        win.evaluate_js("document.documentElement.classList.add('fox-admin'); var a=document.getElementById('admin-login-row'), b=document.getElementById('admin-active-row'); if(a) a.classList.add('hidden'); if(b) b.classList.remove('hidden');")
                    except Exception:
                        pass
                self._json(res)
            elif self.path == "/admin-lock":
                res = engine.vault.lock_admin()
                if win is not None:
                    try:
                        win.evaluate_js("document.documentElement.classList.remove('fox-admin'); var a=document.getElementById('admin-login-row'), b=document.getElementById('admin-active-row'); if(a) a.classList.remove('hidden'); if(b) b.classList.add('hidden'); var d=document.querySelector('.nav-btn[data-view=\"dashboard\"]'); if(d) d.click();")
                    except Exception:
                        pass
                self._json(res)
            else:
                self._json({"ok": False, "message": "bilinmeyen yol"}, 404)
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 8799), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server
def main() -> None:
    mutex = _acquire_single_instance()
    if mutex is None:
        return
    start_minimized = "--minimized" in sys.argv
    engine = FoxEngine()
    window_ref: dict[str, Any] = {"win": None, "quitting": False, "ready": False}
    def show_window() -> None:
        win = window_ref["win"]
        if win:
            try:
                win.show()
                win.restore()
            except Exception:
                pass
    def quit_app() -> None:
        window_ref["quitting"] = True
        engine.stop()
        tray.stop()
        win = window_ref["win"]
        if win:
            try:
                win.destroy()
            except Exception:
                pass
    tray = TrayController(
        on_show=show_window,
        on_connect=lambda: threading.Thread(target=engine.connect, daemon=True).start(),
        on_disconnect=lambda: threading.Thread(target=engine.disconnect_session, daemon=True).start(),
        on_toggle_warp=lambda: threading.Thread(target=engine.toggle_warp, daemon=True).start(),
        on_quit=quit_app,
    )
    def push_to_ui(event_type: str, payload: dict[str, Any]) -> None:
        if event_type == "state":
            tray.update(payload)
        elif event_type == "kick_prompt":
            show_window()
            if engine.vault.get_settings().get("notifications", True):
                tray.notify("Başka Cihaz Bağlı!", "Diğer cihazın oturumunu sonlandırmak için onayınız bekleniyor.")
        elif event_type == "notify":
            if engine.vault.get_settings().get("notifications", True):
                tray.notify(payload.get("title", "Fox"), payload.get("message", ""))
        win = window_ref["win"]
        if win and window_ref["ready"]:
            try:
                data_json = json.dumps(payload, ensure_ascii=False)
                win.evaluate_js(f"window.__pulseEvent && window.__pulseEvent({json.dumps(event_type)}, {data_json});")
            except Exception:
                pass
    engine.subscribe(push_to_ui)
    api = DesktopAPI(engine, lambda: window_ref["win"])
    ui_index = _resource_path("ui/index.html")
    win = webview.create_window(
        title="Fox",
        url=ui_index.as_uri(),
        js_api=api,
        width=1100,
        height=740,
        min_size=(840, 600),
        background_color="#1b1f23",
        hidden=start_minimized,
    )
    window_ref["win"] = win
    def on_closing() -> bool:
        if window_ref["quitting"]:
            return True
        if engine.vault.get_settings().get("minimize_to_tray", True):
            win.hide()
            return False
        window_ref["quitting"] = True
        engine.stop()
        tray.stop()
        return True
    def on_loaded() -> None:
        window_ref["ready"] = True
        push_to_ui("state", engine.get_snapshot())
    win.events.closing += on_closing
    win.events.loaded += on_loaded
    tray.start()
    engine.start()
    _start_control_server(engine, window_ref)
    try:
        webview.start(gui="edgechromium", debug=False)
    finally:
        engine.stop()
        tray.stop()
        ctypes.windll.kernel32.CloseHandle(mutex)
def _log_crash(exc: BaseException) -> None:
    import traceback
    from core.vault import APP_DIR
    try:
        APP_DIR.mkdir(parents=True, exist_ok=True)
        (APP_DIR / "crash.log").write_text(traceback.format_exc(), encoding="utf-8")
    except Exception:
        pass
if __name__ == "__main__":
    try:
        main()
    except Exception as _exc:
        _log_crash(_exc)
        raise
