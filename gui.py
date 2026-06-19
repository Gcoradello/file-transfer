import os
import signal
import subprocess
import threading
from pathlib import Path

import gi
gi.require_version("Gtk", "3.0")
gi.require_version("AyatanaAppIndicator3", "0.1")
from gi.repository import Gtk, AyatanaAppIndicator3 as AppIndicator

VENV_PYTHON = Path(__file__).parent / ".venv" / "bin" / "python"
SERVER_SCRIPT = Path(__file__).parent / "server.py"
ICON = str(Path(__file__).parent / "icon.png")

server_process = None


def start_server():
    global server_process
    server_process = subprocess.Popen(
        [str(VENV_PYTHON), str(SERVER_SCRIPT)],
        cwd=str(Path(__file__).parent),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
        start_new_session=True,
    )


def stop_server(_):
    if server_process:
        try:
            os.killpg(os.getpgid(server_process.pid), signal.SIGTERM)
        except Exception:
            server_process.terminate()
        server_process.wait()
    Gtk.main_quit()


threading.Thread(target=start_server, daemon=True).start()

indicator = AppIndicator.Indicator.new(
    "file-transfer",
    ICON,
    AppIndicator.IndicatorCategory.APPLICATION_STATUS,
)
indicator.set_status(AppIndicator.IndicatorStatus.ACTIVE)
indicator.set_icon_full(ICON, "File Transfer")

menu = Gtk.Menu()

item_label = Gtk.MenuItem(label="Servidor ativo — arquivos.local:8000")
item_label.set_sensitive(False)
menu.append(item_label)

menu.append(Gtk.SeparatorMenuItem())

item_stop = Gtk.MenuItem(label="Parar servidor")
item_stop.connect("activate", stop_server)
menu.append(item_stop)

menu.show_all()
indicator.set_menu(menu)

Gtk.main()
