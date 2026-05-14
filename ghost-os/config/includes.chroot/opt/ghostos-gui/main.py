import gi
import os
import pydbus
import threading
import json
import urllib.request

gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Gtk, Adw, GLib, Gio

class GhostOSGui(Adw.Application):
    def __init__(self, **kwargs):
        super().__init__(application_id='org.ghostos.controlpanel',
                         flags=Gio.ApplicationFlags.FLAGS_NONE)

    def do_activate(self):
        self.win = GhostOSWindow(application=self)
        self.win.present()

class GhostOSWindow(Adw.ApplicationWindow):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.set_title("GhostOS Control Panel")
        self.set_default_size(600, 500)
        
        # Initialize D-Bus for unprivileged system queries
        try:
            self.bus = pydbus.SystemBus()
        except Exception as e:
            print(f"Error connecting to System Bus: {e}")
            self.bus = None

        self.main_box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        self.set_content(self.main_box)

        # Header Bar
        self.header = Adw.HeaderBar()
        self.main_box.append(self.header)

        # Content
        self.view_stack = Adw.ViewStack()
        self.main_box.append(self.view_stack)

        # Status Page
        self.status_page = self.create_status_page()
        self.view_stack.add_titled(self.status_page, "status", "Status")

        # Network Page
        self.network_page = self.create_network_page()
        self.view_stack.add_titled(self.network_page, "network", "Network")

        # Swarm Page
        self.swarm_page = self.create_swarm_page()
        self.view_stack.add_titled(self.swarm_page, "swarm", "Swarm")

        # Switcher
        self.view_switcher_bar = Adw.ViewSwitcherBar(stack=self.view_stack)
        self.main_box.append(self.view_switcher_bar)
        self.view_switcher_bar.set_reveal(True)

        # Refresh timer
        GLib.timeout_add_seconds(2, self.refresh_status)

    def create_status_page(self):
        page = Adw.StatusPage(title="GhostOS Status",
                               description="System health and security overview")
        
        clamp = Adw.Clamp()
        page.set_child(clamp)

        list_box = Gtk.ListBox()
        list_box.set_selection_mode(Gtk.SelectionMode.NONE)
        list_box.add_css_class("boxed-list")
        clamp.set_child(list_box)

        # Tor Status
        self.tor_row = Adw.ActionRow(title="Tor Service")
        self.tor_status_img = Gtk.Image.new_from_icon_name("network-error-symbolic")
        self.tor_row.add_suffix(self.tor_status_img)
        list_box.append(self.tor_row)

        # Kill-switch Status
        self.firewall_row = Adw.ActionRow(title="Kill-Switch (Firewall)")
        self.firewall_status_img = Gtk.Image.new_from_icon_name("security-high-symbolic")
        self.firewall_row.add_suffix(self.firewall_status_img)
        list_box.append(self.firewall_row)

        return page

    def create_network_page(self):
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=20)
        page.set_margin_start(20)
        page.set_margin_end(20)
        page.set_margin_top(20)

        # MAC Address
        self.mac_label = Gtk.Label(label="MAC Address: Unknown")
        page.append(self.mac_label)

        # Public IP (via Tor)
        self.ip_label = Gtk.Label(label="Tor Exit IP: Checking...")
        page.append(self.ip_label)

        # Action Buttons
        btn_box = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        page.append(btn_box)

        self.refresh_btn = Gtk.Button(label="Refresh Network")
        self.refresh_btn.connect("clicked", self.on_refresh_clicked)
        btn_box.append(self.refresh_btn)

        return page

    def create_swarm_page(self):
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        page.set_margin_all(20)

        page.append(Gtk.Label(label="Agent Kali Security Swarm"))

        self.intent_entry = Gtk.Entry()
        self.intent_entry.set_placeholder_text("Enter security intent (e.g., Scan 192.168.1.1)")
        page.append(self.intent_entry)

        self.run_swarm_btn = Gtk.Button(label="Execute Swarm")
        self.run_swarm_btn.connect("clicked", self.on_run_swarm_clicked)
        page.append(self.run_swarm_btn)

        self.swarm_log = Gtk.TextView()
        self.swarm_log.set_editable(False)
        self.swarm_log.set_cursor_visible(False)
        
        scroll = Gtk.ScrolledWindow()
        scroll.set_child(self.swarm_log)
        scroll.set_vexpand(True)
        page.append(scroll)

        return page

    def on_run_swarm_clicked(self, button):
        intent = self.intent_entry.get_text()
        if not intent: return
        
        self.swarm_log.get_buffer().set_text(f"[*] Dispatching intent to Swarm API: {intent}\n")
        self.run_swarm_btn.set_sensitive(False)
        
        def run_api():
            try:
                data = json.dumps({"intent": intent}).encode('utf-8')
                req = urllib.request.Request("http://127.0.0.1:8000/execute", data=data, 
                                             headers={'Content-Type': 'application/json'})
                with urllib.request.urlopen(req, timeout=300) as response:
                    res = json.loads(response.read().decode('utf-8'))
                    
                GLib.idle_add(self.update_swarm_log, res)
            except Exception as e:
                GLib.idle_add(self.update_swarm_log, {"status": "error", "error": str(e)})

        threading.Thread(target=run_api, daemon=True).start()

    def update_swarm_log(self, response):
        self.run_swarm_btn.set_sensitive(True)
        buffer = self.swarm_log.get_buffer()
        if response.get("status") == "success":
            result = response.get("result", {})
            findings = result.get("findings", "No findings.")
            report = result.get("report_path", "N/A")
            buffer.insert_at_cursor(f"\n[+] SWARM COMPLETE\n\nFindings:\n{findings}\n\nReport: {report}\n")
        else:
            buffer.insert_at_cursor(f"\n[!] ERROR: {response.get('error')}\n")

    def refresh_status(self):
        # Check Tor via systemd D-Bus
        tor_active = self.check_service_active("tor.service")
        if tor_active:
            self.tor_status_img.set_from_icon_name("emblem-ok-symbolic")
            self.tor_row.set_subtitle("Connected")
        else:
            self.tor_status_img.set_from_icon_name("network-error-symbolic")
            self.tor_row.set_subtitle("Disconnected")

        # Check Active Interface MAC via NetworkManager D-Bus
        mac = self.get_mac_address()
        self.mac_label.set_text(f"Active MAC: {mac}")

        return True

    def check_service_active(self, service_name):
        if not self.bus: return False
        try:
            # systemd units are escaped in D-Bus paths: . -> _2e, - -> _2d
            escaped_name = service_name.replace('-', '_2d').replace('.', '_2e')
            unit_path = f"/org/freedesktop/systemd1/unit/{escaped_name}"
            unit = self.bus.get('org.freedesktop.systemd1', unit_path)
            return unit.ActiveState == "active"
        except Exception:
            # Fallback for units not loaded
            return False

    def get_mac_address(self):
        if not self.bus: return "Bus Error"
        try:
            nm = self.bus.get('org.freedesktop.NetworkManager', '/org/freedesktop/NetworkManager')
            devices = nm.GetDevices()
            for dev_path in devices:
                dev = self.bus.get('org.freedesktop.NetworkManager', dev_path)
                # State 100 = NM_DEVICE_STATE_ACTIVATED
                if dev.State == 100:
                    return dev.HwAddress
            return "No Active Link"
        except Exception:
            return "Error"

    def on_refresh_clicked(self, button):
        self.refresh_status()

if __name__ == "__main__":
    app = GhostOSGui()
    app.run(None)
