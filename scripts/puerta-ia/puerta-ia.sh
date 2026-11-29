#!/bin/bash
# PUERTA IA · un único Ollama compartido por todas las apps del Mac (Cabra Beats, Oficina, fábrica, Suite, Booker Brody…)
# Todas entran por la misma dirección: http://127.0.0.1:11434 — a la vez y por igual (cola compartida, sin segundos servidores).
# Uso:  puerta-ia.sh            → arranca el servidor (lo usa el LaunchAgent es.islandcrew.puerta-ia)
#       puerta-ia.sh estado     → muestra si está viva, qué modelos hay y cuáles están cargados en memoria
#       puerta-ia.sh reiniciar  → reinicia la puerta
MODELOS_T5="/Volumes/T5 EVO/IslandCrew/ollama_models"
OLLAMA_BIN="$(command -v ollama || echo /opt/homebrew/bin/ollama)"
URL="http://127.0.0.1:11434"

case "$1" in
  estado)
    if curl -s -m 3 "$URL/api/version" >/dev/null; then
      echo "Puerta IA: VIVA en $URL"
      echo "Modelos disponibles:"; curl -s -m 5 "$URL/api/tags" | /usr/bin/python3 -c "import sys,json;[print('  ·',m['name']) for m in json.load(sys.stdin)['models']]"
      echo "Cargados en memoria ahora:"; curl -s -m 5 "$URL/api/ps" | /usr/bin/python3 -c "import sys,json;ms=json.load(sys.stdin)['models'];[print('  ·',m['name']) for m in ms] or print('  (ninguno, se cargan al pedirlos)')"
    else
      echo "Puerta IA: APAGADA. ¿Está conectado el disco T5 EVO? Registro: ~/IslandCrewAI/puerta-ia/puerta-ia.log"
    fi
    exit 0 ;;
  reiniciar)
    launchctl kickstart -k "gui/$(id -u)/es.islandcrew.puerta-ia" && echo "Puerta IA reiniciada."; exit 0 ;;
esac

# Espera al disco T5 EVO (no se cierra: en cuanto lo conectas, la puerta se abre sola)
until [ -d "$MODELOS_T5/manifests" ]; do echo "$(date '+%F %T') esperando al disco T5 EVO…"; sleep 15; done

export OLLAMA_HOST="127.0.0.1:11434"
export OLLAMA_MODELS="$MODELOS_T5"
export OLLAMA_NUM_PARALLEL=1          # una petición a la vez, las demás en cola: menos memoria
export OLLAMA_MAX_LOADED_MODELS=1     # un solo modelo en memoria (16 GB)
export OLLAMA_MAX_QUEUE=256           # el resto espera su turno en orden de llegada: nadie se queda fuera
export OLLAMA_KEEP_ALIVE=5m           # se suelta pronto para dejar memoria a la música
export OLLAMA_FLASH_ATTENTION=1
export OLLAMA_KV_CACHE_TYPE=q8_0      # menos memoria por conversación
exec "$OLLAMA_BIN" serve
