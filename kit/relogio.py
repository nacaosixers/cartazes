#!/usr/bin/env python3
"""Relógio do ao vivo: diz se o momento do comentário chegou e quando conferir de novo.

Uso (com o que o placar ao vivo devolveu: fetch_sports_data ou o scoreboard da ESPN):
  python3 kit/relogio.py --momento q1 --status inprogress --quarto 1 --relogio 5:12
  python3 kit/relogio.py --momento q1 --status STATUS_END_PERIOD --quarto 1 --relogio 0.0
O status pode vir como o fetch_sports_data dá (inprogress, halftime, complete...) ou como a ESPN dá
(STATUS_IN_PROGRESS, STATUS_END_PERIOD, STATUS_HALFTIME, STATUS_FINAL...). O relógio aceita "5:12" e,
no último minuto, o formato da ESPN em segundos ("45.2").

Momentos, na ordem: bola, meio1, q1, meio2, intervalo, meio3, q3, reta, clutch, fim.
(meio = metade do quarto, com uns 6 minutos no relógio; clutch = último minuto e meio do 4º quarto.)
Saída, uma linha:
  agora       poste o comentário desse momento
  esperar N   marque send_later para daqui a N minutos e termine
  passou      o momento já passou: não poste, siga para o próximo

Fatores (minutos reais por minuto de jogo) medidos em Magic x 76ers, 18/11, e conferidos em 76ers x Bucks, 21/11:
1º quarto 2,2; 2º 2,8; 3º 2,3; 4º 2,6, e os 2 últimos minutos levam de 9 a 15 minutos (jogo apertado demora mais).
Intervalo de 15 minutos; troca de quarto, 2. Ajuste FATOR se os jogos mostrarem outro ritmo.
Ajuste de 29/11, com os logs de 23, 25 e 27/11: o intervalo durou 15 minutos nos três jogos, e a conferência
do meio do 3º quarto chegava com o quarto começando (11:39 e 11:19 no relógio), porque esperava só 14
minutos. Agora espera o intervalo inteiro mais 6 minutos de jogo. E os fins de quarto chegavam com 10 a
48 segundos ainda no relógio, o que custava uma conferência a mais: agora o relógio mira 2 minutos depois
do fim (o placar do quarto continua valendo no começo do quarto seguinte, então chegar um pouco depois
não perde o momento).
"""
import argparse

FATOR = {1: 2.2, 2: 2.8, 3: 2.3, 4: 2.6}
FATOR_PRORROGACAO = 3.0
TROCA = 2          # minutos reais entre o 1º e o 2º quarto, e entre o 3º e o 4º
INTERVALO = 15     # minutos reais de intervalo
FIM_LENTO = 9      # minutos reais dos 2 últimos minutos do jogo
FOLGA = 1.5        # chegar um pouco antes do momento (meio de quarto, reta, clutch)
FOLGA_FIM = 2      # chegar um pouco depois do fim do quarto (q1, intervalo, q3)
MIN_ESPERA = 2

STATUS = {
    "inprogress": "inprogress", "in": "inprogress", "endperiod": "inprogress", "endofperiod": "inprogress",
    "halftime": "halftime",
    "complete": "complete", "closed": "complete", "final": "complete", "post": "complete",
    "scheduled": "scheduled", "created": "scheduled", "pre": "scheduled", "delayed": "scheduled",
    "postponed": "postponed", "canceled": "cancelled", "cancelled": "cancelled",
}


def status_normal(status):
    s = status.strip().lower().replace("status_", "").replace("_", "").replace(" ", "")
    return STATUS.get(s, s)


def minutos(relogio):
    r = relogio.strip()
    if ":" not in r:          # ESPN no último minuto: "45.2" são segundos
        return float(r or 0) / 60
    m, _, s = r.partition(":")
    return int(m or 0) + float(s or 0) / 60


def ate_fim_do_quarto(q, c):
    """Minutos reais até o fim do quarto q, com c minutos no relógio."""
    return c * FATOR.get(q, FATOR_PRORROGACAO)


def quarto_inteiro(q):
    return 12 * FATOR[q]


def esperar(n):
    return f"esperar {max(MIN_ESPERA, round(n - FOLGA))}"


def depois(n):
    """Para fim de quarto: mira um pouco depois do fim."""
    return f"esperar {max(MIN_ESPERA, round(n + FOLGA_FIM))}"


MEIO_MAX, MEIO_MIN = 7, 4   # janela do "meio do quarto": entre 7 e 4 minutos no relógio


def meio(qalvo, q, c):
    """Metade do quarto qalvo (uns 6 minutos no relógio)."""
    if q == qalvo:
        if c > MEIO_MAX:
            return esperar((c - 6) * FATOR[qalvo])
        return "agora" if c >= MEIO_MIN else "passou"
    if q == qalvo - 1:
        pausa = INTERVALO if qalvo == 3 else TROCA
        return esperar(ate_fim_do_quarto(q, c) + pausa + 6 * FATOR[qalvo])
    return "passou" if q > qalvo else esperar(10)


def decide(momento, status, q, c):
    status = status_normal(status)
    if status in ("scheduled", "created"):
        return "esperar 3" if momento == "bola" else "esperar 10"
    if status in ("postponed", "cancelled"):
        return "passou"
    if status in ("complete", "closed"):
        return "agora" if momento == "fim" else "passou"
    if status == "halftime":
        if momento == "intervalo":
            return "agora"
        if momento in ("bola", "meio1", "q1", "meio2"):
            return "passou"
        # o comentário do intervalo sai logo no começo dele: conte o intervalo quase inteiro
        if momento == "meio3":
            return esperar(INTERVALO - 1 + 6 * FATOR[3])
        if momento == "q3":
            return depois(INTERVALO - 1 + quarto_inteiro(3))
        return "esperar 40"

    # jogo rolando
    if momento == "bola":
        return "agora" if q == 1 else "passou"

    if momento == "meio1":
        return meio(1, q, c)
    if momento == "meio2":
        return meio(2, q, c)
    if momento == "meio3":
        return meio(3, q, c)

    if momento == "clutch":  # último minuto e meio do 4º quarto (o texto só sai se a diferença for de até 5)
        if q <= 3:
            return esperar(ate_fim_do_quarto(q, c) + TROCA + 10 * FATOR[4])
        if q == 4:
            if c > 2.5:
                return esperar((c - 2.5) * FATOR[4] + 4)
            if c > 1.5:
                return esperar((c - 1.5) * 4)
            return "agora" if c > 0 else "passou"
        return "passou"

    if momento == "q1":
        if q == 1:
            return "agora" if c == 0 else depois(ate_fim_do_quarto(1, c))
        if q == 2 and c >= 10:
            return "agora"  # placar do fim do 1º pelo placar por quarto
        return "passou"

    if momento == "intervalo":
        if q == 1:
            return depois(ate_fim_do_quarto(1, c) + TROCA + quarto_inteiro(2))
        if q == 2:
            return "agora" if c == 0 else depois(ate_fim_do_quarto(2, c))
        return "passou"

    if momento == "q3":
        if q == 2:
            return depois(ate_fim_do_quarto(2, c) + INTERVALO + quarto_inteiro(3))
        if q == 3:
            return "agora" if c == 0 else depois(ate_fim_do_quarto(3, c))
        if q == 4 and c >= 10:
            return "agora"  # placar do fim do 3º pelo placar por quarto
        return "passou"

    if momento == "reta":  # 4º quarto entre 6min30 e 2min30 para o fim
        if q == 3:
            return esperar(ate_fim_do_quarto(3, c) + TROCA + (12 - 6) * FATOR[4])
        if q == 4:
            if c > 6.5:
                return esperar((c - 6) * FATOR[4])
            return "agora" if c >= 2.5 else "passou"
        return "passou"

    if momento == "fim":
        if q <= 3:
            return esperar(ate_fim_do_quarto(q, c) + 20)
        if q == 4:
            if c > 2:
                return esperar((c - 2) * FATOR[4] + FIM_LENTO)
            return "esperar 3"
        return esperar(max(3, c * FATOR_PRORROGACAO))  # prorrogação

    raise SystemExit(f"momento desconhecido: {momento}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--momento", required=True, choices=["bola", "meio1", "q1", "meio2", "intervalo", "meio3", "q3", "reta", "clutch", "fim"])
    ap.add_argument("--status", required=True)
    ap.add_argument("--quarto", type=int, default=0)
    ap.add_argument("--relogio", default="12:00")
    a = ap.parse_args()
    print(decide(a.momento, a.status, a.quarto, minutos(a.relogio)))


if __name__ == "__main__":
    main()
