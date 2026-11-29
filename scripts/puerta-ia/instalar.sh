#!/bin/bash
# Instala la PUERTA IA como único Ollama del Mac (arranca sola al encender, espera al T5 EVO, se reinicia si cae).
# Retira los servidores sueltos anteriores (com.bookerbrody.ollama y el del puerto 11435) sin borrar nada: su plist queda en _antiguo/.
set -e
AQUI="$(cd "$(dirname "$0")" && pwd)"; DEST="$HOME/IslandCrewAI/puerta-ia"; UIDN="$(id -u)"
PL="$HOME/Library/LaunchAgents/es.islandcrew.puerta-ia.plist"
mkdir -p "$DEST/_antiguo"; cp "$AQUI/puerta-ia.sh" "$DEST/puerta-ia.sh"; chmod +x "$DEST/puerta-ia.sh"

# 1) Retirar los Ollama anteriores
for viejo in com.bookerbrody.ollama; do
  f="$HOME/Library/LaunchAgents/$viejo.plist"
  launchctl bootout "gui/$UIDN/$viejo" 2>/dev/null || true
  [ -f "$f" ] && mv "$f" "$DEST/_antiguo/" && echo "Retirado $viejo (copia en $DEST/_antiguo)"
done
pkill -f "ollama serve" 2>/dev/null || true; sleep 2

# 2) La puerta
cat > "$PL" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0"><dict>
  <key>Label</key><string>es.islandcrew.puerta-ia</string>
  <key>ProgramArguments</key><array><string>/bin/bash</string><string>$DEST/puerta-ia.sh</string></array>
  <key>EnvironmentVariables</key><dict><key>HOME</key><string>$HOME</string><key>PATH</key><string>/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin</string></dict>
  <key>RunAtLoad</key><true/><key>KeepAlive</key><true/><key>ThrottleInterval</key><integer>10</integer>
  <key>StandardOutPath</key><string>$DEST/puerta-ia.log</string><key>StandardErrorPath</key><string>$DEST/puerta-ia.log</string>
</dict></plist>
EOF
launchctl bootout "gui/$UIDN/es.islandcrew.puerta-ia" 2>/dev/null || true
launchctl bootstrap "gui/$UIDN" "$PL"

# 3) Todas las apps a la misma dirección y carpeta de modelos
ENV="$HOME/.islandcrew-env"; touch "$ENV"
sed -i '' '/OLLAMA_URL=/d;/OLLAMA_MODELS=/d;/OLLAMA_HOST=/d' "$ENV"
printf 'export OLLAMA_URL=http://127.0.0.1:11434\nexport OLLAMA_MODELS="/Volumes/T5 EVO/IslandCrew/ollama_models"\n' >> "$ENV"
OF="$HOME/callcenter/ISLAND_CREW_AI_OFFICE/.env"
[ -f "$OF" ] && sed -i '' 's#^OLLAMA_URL=.*#OLLAMA_URL=http://127.0.0.1:11434#' "$OF"

# 4) Comprobación
for i in $(seq 1 24); do curl -s -m 2 http://127.0.0.1:11434/api/version >/dev/null && break; sleep 5; done
"$DEST/puerta-ia.sh" estado
