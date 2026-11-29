#!/bin/bash
# VIGILANTE de Island Crew · cada 2 minutos comprueba que todo lo de la música y la IA funciona y lo arregla solo.
#   · Puerta IA (Ollama compartido): si no responde, la reinicia.
#   · Cabra Beats: si está abierta pero colgada (no responde 2 veces seguidas), la cierra para que el Dock la abra limpia.
#     Nunca la toca mientras está creando o respondiendo.
#   · Motor de música (ACE-Step): si está colgado (vivo pero sin responder 2 veces), lo reinicia. Si está apagado no pasa nada: se enciende al crear.
#   · Pillow: comprueba que la librería de las portadas carga en el Python de Cabra Beats.
#   · Disco T5 y espacio del disco interno: si algo falla y no se puede arreglar solo, avisa con una notificación del Mac.
# Registro: ~/IslandCrewAI/puerta-ia/vigilante.log   ·   Uso manual: vigilante.sh  (hace una comprobación y la muestra)
LOG="$HOME/IslandCrewAI/puerta-ia/vigilante.log"; EST="$HOME/IslandCrewAI/puerta-ia/.vigilante"; mkdir -p "$EST"
UIDN="$(id -u)"; ahora() { date '+%F %T'; }
apunta() { echo "$(ahora) $*" | tee -a "$LOG"; }
avisa() {  # notificación del Mac, como mucho una por hora y por motivo
  local k="$EST/aviso-$1"; [ -f "$k" ] && [ $(( $(date +%s) - $(stat -f %m "$k") )) -lt 3600 ] && return
  touch "$k"; osascript -e "display notification \"$2\" with title \"Island Crew · Vigilante\"" >/dev/null 2>&1
}
fallos() { local f="$EST/fallo-$1"; if [ "$2" = "+" ]; then echo $(( $(cat "$f" 2>/dev/null || echo 0) + 1 )) > "$f"; else rm -f "$f"; fi; cat "$f" 2>/dev/null || echo 0; }
reciente() { [ -f "$1" ] && [ $(( $(date +%s) - $(stat -f %m "$1") )) -lt "$2" ]; }  # el programa ha escrito hace poco = está trabajando
vivo() { curl -s -m "${2:-8}" -o /dev/null -w '%{http_code}' "$1" 2>/dev/null | grep -qE '^(200|404)$'; }

# 1) Puerta IA
if vivo http://127.0.0.1:11434/api/version 5; then fallos ollama - >/dev/null; echo "OK  Puerta IA (Ollama)"
else n=$(fallos ollama +); apunta "Puerta IA no responde ($n)"
  if [ "$n" -ge 2 ]; then launchctl kickstart -k "gui/$UIDN/es.islandcrew.puerta-ia" >/dev/null 2>&1; apunta "Puerta IA reiniciada"; fallos ollama - >/dev/null; fi
fi

# 2) Cabra Beats (solo si está abierta)
INFO="$HOME/IslandCrewAI/cabra-beats-app.json"
if [ -f "$INFO" ]; then
  PID=$(/usr/bin/python3 -c "import json;print(json.load(open('$INFO'))['pid'])" 2>/dev/null); PT=$(/usr/bin/python3 -c "import json;print(json.load(open('$INFO'))['port'])" 2>/dev/null)
  if [ -n "$PID" ] && kill -0 "$PID" 2>/dev/null; then
    if vivo "http://127.0.0.1:$PT/" 20; then fallos cabra - >/dev/null; echo "OK  Cabra Beats (abierta)"
    else n=$(fallos cabra +); apunta "Cabra Beats no responde ($n)"
      if [ "$n" -ge 2 ] && ! reciente "$HOME/IslandCrewAI/cabra-beats-app.log" 300; then kill "$PID" 2>/dev/null; sleep 3; kill -9 "$PID" 2>/dev/null; apunta "Cabra Beats estaba colgada: cerrada. Ábrela desde el Dock."; avisa cabra "Cabra Beats se había colgado y la he cerrado. Ábrela otra vez desde el Dock."; fallos cabra - >/dev/null; fi
    fi
  else echo "--  Cabra Beats cerrada (normal)"; fi
fi

# 3) Motor de música
if pgrep -f "acestep|start_api_server_macos" >/dev/null; then
  if vivo http://127.0.0.1:8001/health 30; then fallos ace - >/dev/null; echo "OK  Motor de música (ACE-Step)"
  else n=$(fallos ace +); apunta "Motor de música no responde ($n)"
    if [ "$n" -ge 3 ] && ! reciente "$HOME/IslandCrewAI/acestep.log" 600 && ! reciente "$HOME/IslandCrewAI/cabra-beats-app.log" 600; then pkill -f acestep-api; pkill -f start_api_server_macos; apunta "Motor de música colgado: reiniciado (se vuelve a encender al crear)"; fallos ace - >/dev/null; fi
  fi
else echo "--  Motor de música apagado (se enciende al crear)"; fi

# 4) Pillow en los Python que puede usar Cabra Beats
ok_pil=0; for c in "$HOME/IslandCrewAI/ACE-Step-1.5/.venv/bin/python3" /Library/Frameworks/Python.framework/Versions/Current/bin/python3 /opt/homebrew/bin/python3; do
  [ -x "$c" ] && /usr/bin/arch -arm64 "$c" -c "from PIL import Image" >/dev/null 2>&1 && { ok_pil=1; break; }; done
if [ $ok_pil = 1 ]; then echo "OK  Pillow (portadas)"; else apunta "Ningún Python tiene Pillow"; /opt/homebrew/bin/python3 -m pip install --user --break-system-packages -q Pillow >/dev/null 2>&1 && apunta "Pillow reinstalada"; fi

# 5) Discos
if [ -d "/Volumes/T5 EVO/IslandCrewAI" ]; then echo "OK  Disco T5 EVO"; else apunta "Falta el disco T5 EVO"; avisa t5 "El disco T5 EVO no está conectado: sin él no hay música ni IA de letras."; fi
LIB=$(df -k / | tail -1 | awk '{printf "%.1f", $4/1048576}')
if awk "BEGIN{exit !($LIB < 5)}"; then apunta "Disco interno con $LIB GB libres"; avisa disco "Al Mac le quedan $LIB GB libres. Para crear música necesita unos 10 GB: reinicia el Mac o libera espacio."; else echo "OK  Disco interno: $LIB GB libres"; fi

# el registro no crece sin fin
[ -f "$LOG" ] && [ $(wc -l < "$LOG") -gt 2000 ] && tail -1000 "$LOG" > "$LOG.tmp" && mv "$LOG.tmp" "$LOG"
exit 0
