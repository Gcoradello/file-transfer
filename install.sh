#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
DESKTOP_DIR="$(xdg-user-dir DESKTOP)"
DESKTOP_FILE="$DESKTOP_DIR/file-transfer.desktop"

if [ -f "$DESKTOP_FILE" ]; then
    echo "O ícone já existe na área de trabalho: $DESKTOP_FILE"
    read -r -p "Deseja substituí-lo? [s/N] " resposta
    if [[ ! "$resposta" =~ ^[Ss]$ ]]; then
        echo "Instalação cancelada."
        exit 0
    fi
fi

cat > "$DESKTOP_FILE" <<EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=File Transfer
Comment=Servidor de transferência de arquivos
Exec=$PROJECT_DIR/launch.sh
Icon=$PROJECT_DIR/icon.png
Terminal=false
Categories=Network;
EOF

chmod +x "$DESKTOP_FILE"

echo "Ícone criado em: $DESKTOP_FILE"
