#!/bin/bash
# Cartazes do intervalo e do pós-jogo, para a conversa ou para uma sessão própria do jogo.
# Fica no repositório porque scripts soltos em /home/claude somem quando o ambiente é trocado.
#
# Uso: kit/posjogo.sh DATA MANDANTE VISITANTE "RÓTULO" comando [argumentos]
#   DATA 2026-12-12 | RÓTULO "Sáb 12/12" (vai no cartaz) | PM = pontos do mandante (sempre o primeiro)
#   trava                                        marca no registro que o pós-jogo está em andamento
#   intervalo PM PV "frase"                      cartaz do intervalo, push e a URL
#   cartaz PM PV "frase"                         placar final e story (sem push)
#   numeros NUM "rótulo" "texto" CAMP "texto"    número do jogo, campanha e as versões do TikTok (sem push)
#   pergunta "linha 1" "linha 2" "A) .. B) .."   cartaz da pergunta (texto até 14 palavras; sem push)
#   push                                         commit e push dos cartazes do dia, com as URLs e o código HTTP
# Para o rodapé do commit, use a variável COMMIT_TAIL (começando com duas quebras de linha).
set -eo pipefail
cd "$(dirname "$0")/.."
DATA=$1; MAN=$2; VIS=$3; ROT=$4; CMD=$5; shift 5
D=dias/$DATA
mkdir -p "$D"
slug() { echo "$1" | tr '[:upper:]' '[:lower:]' | sed 's/ /-/g'; }
JOGO="$(slug "$MAN")-x-$(slug "$VIS")"
if [ "$MAN" = "76ers" ]; then ADV=$(slug "$VIS"); else ADV=$(slug "$MAN"); fi
RAW=https://raw.githubusercontent.com/nacaosixers/cartazes/main
TAIL=${COMMIT_TAIL:-}

case "$CMD" in
  trava)
    python3 - "$MAN x $VIS" <<'EOF'
import datetime, json, sys
p = 'estado/registro.json'; r = json.load(open(p))
agora = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).strftime('%Y-%m-%d %H:%M')
r['rodadas']['posjogo'] = f"{agora} em andamento ({sys.argv[1]})"
open(p, 'w').write(json.dumps(r, ensure_ascii=False, indent=2) + '\n')
print(r['rodadas']['posjogo'])
EOF
    git add estado/registro.json && git commit -q -m "Pós-jogo $MAN x $VIS em andamento$TAIL" && git push -q ;;
  intervalo)
    python3 kit/cartaz.py placar --mandante "$MAN" --visitante "$VIS" --pm "$1" --pv "$2" --contexto "Intervalo" \
      --data "$ROT" --frase "$3" --out "$D/intervalo-$JOGO.png"
    git pull -q --rebase; git add "$D/intervalo-$JOGO.png"
    git commit -q -m "Intervalo $MAN $1 x $2 $VIS$TAIL" && git push -q
    sleep 3
    echo "$(curl -s -o /dev/null -w '%{http_code}' "$RAW/$D/intervalo-$JOGO.png") $RAW/$D/intervalo-$JOGO.png" ;;
  cartaz)
    python3 kit/cartaz.py placar --mandante "$MAN" --visitante "$VIS" --pm "$1" --pv "$2" --data "$ROT" \
      --frase "$3" --out "$D/placar-$JOGO.png"
    python3 kit/story.py "$D/placar-$JOGO.png" "$D/story-placar-$JOGO.png" ;;
  numeros)
    python3 kit/cartaz.py numero --numero "$1" --rotulo "$2" --texto "$3" --chip "$MAN x $VIS" --papel azul \
      --out "$D/numero-posjogo-$ADV.png"
    python3 kit/cartaz.py numero --numero "$4" --rotulo "campanha do 76ers" --texto "$5" --chip "Campanha" \
      --papel amarelo --out "$D/numero-campanha-$ADV.png"
    python3 kit/story.py "$D/numero-posjogo-$ADV.png" "$D/tt-posjogo-2-$ADV.png"
    python3 kit/story.py "$D/numero-campanha-$ADV.png" "$D/tt-posjogo-3-$ADV.png" ;;
  pergunta)
    python3 kit/cartaz.py cartaz --kicker "Sua vez" --linha "$1" --linha "$2" --texto "$3" \
      --rodape "Responde nos comentários" --out "$D/pergunta-posjogo-$ADV.png" ;;
  push)
    git pull -q --rebase
    FILES="placar-$JOGO.png story-placar-$JOGO.png numero-posjogo-$ADV.png numero-campanha-$ADV.png pergunta-posjogo-$ADV.png tt-posjogo-2-$ADV.png tt-posjogo-3-$ADV.png"
    for f in $FILES; do if [ -f "$D/$f" ]; then git add "$D/$f"; fi; done
    git commit -q -m "Placar $MAN x $VIS: cartazes do pós-jogo$TAIL" && git push -q
    sleep 3
    for f in $FILES; do
      if [ -f "$D/$f" ]; then printf "%s %s\n" "$(curl -s -o /dev/null -w '%{http_code}' "$RAW/$D/$f")" "$RAW/$D/$f"; fi
    done ;;
  *) echo "comando desconhecido: $CMD"; exit 1 ;;
esac
