#!/bin/bash
unset LD_LIBRARY_PATH
unset LD_PRELOAD
export DISPLAY=${DISPLAY:-:0}
export DBUS_SESSION_BUS_ADDRESS=${DBUS_SESSION_BUS_ADDRESS:-unix:path=/run/user/1000/bus}
bash -c '/usr/bin/python3 /home/pontofinal/Projetos/file-transfer/gui.py' >> /tmp/file-transfer-gui.log 2>&1 &
