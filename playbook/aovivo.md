# Comentários ao vivo no X

Nasceu em 18/11: o Rodrigo ia estar num voo na hora de Magic x 76ers e pediu um motor de comentários durante o jogo, só no X. Combinados que valem:

- **Placar logo depois do fim: em todo jogo**, automático, nos três canais.
- **Comentários durante o jogo: em todo jogo**, automático (20/11). Nas palavras dele: "melhor garantir seus comentários que atraiam mais pessoas".
- **Até 10 momentos por jogo, com o meio dos quartos (23/11).** Cada comentário ao vivo teve 146 impressões em média em 18 e 21/11, quase o dobro da média do X (84).
- **Os posts do Rodrigo durante o jogo são extras.** A corrente não para, não responde e não apaga nada por causa deles. Se um post dele (no `list_posts`, os que não saíram pelo Buffer) deu o placar do mesmo momento há menos de 5 minutos, mude o destaque do seu.
- **Jogo sem comentários, se ele pedir:** grave `comentarios` false no quadro do jogo; a sessão do jogo então só faz o placar final.

## Como roda (desde 04/12)

A tarefa diária do ao vivo foi desligada em 04/12, a pedido do Rodrigo: nas tarefas automáticas o placar da ESPN trava pedindo permissão (falhou em 01, 02 e 04/12). Os jogos rodam pela conversa do Claude, que tem `fetch_sports_data`: um despertador por jogo (início + 8 min), marcado com antecedência, e a corrente com `send_later`. Regra nova: em cada conferência, marque o próximo despertador ANTES de escrever e postar (em 02/12 a conversa parou entre o texto e o despertador, e a corrente morreu por 1 hora). No primeiro despertador do jogo, marque também a guarda (início + 2h40). O desenho abaixo, da sessão própria por jogo, fica como referência para quando a leitura do placar for resolvida.

- **Tabela (10/12):** a liga acrescenta jogos depois da Copa NBA. Todo pós-jogo confere a tabela dos 10 dias seguintes e marca qualquer jogo novo; se o próximo jogo estiver a mais de 2 dias, marque uma conferência da tabela no meio do intervalo.
- **Imagens (11/12):** poste a imagem pelo link raw do GitHub, direto no `create_post` (`assets: [{"image": {"url": "https://raw.githubusercontent.com/...png", "metadata": {"altText": "..."}}}]`), como as rotinas fazem. Nunca use o `upload_asset` do Buffer: ele pede uma permissão que a conexão não tem, e em 10/12 a chamada ficou presa e travou a conversa por 17 horas.
- **Pós-jogo (11/12):** use `kit/posjogo.sh DATA MANDANTE VISITANTE "RÓTULO" comando` (cabeçalho do arquivo); scripts soltos em /home/claude somem quando o ambiente da sessão é trocado.
- **Aprovação (21/12):** em 21/12 o `create_post` do Buffer (e o `create_trigger`) passou a pedir aprovação no app a cada chamada; sem resposta, o post é cancelado quando chega a conferência seguinte, e nada saiu de 21h09 a 22h54. Se acontecer: avise o Rodrigo na hora (mensagem e notificação no celular) pedindo para liberar sempre o `create_post` do Buffer; siga a corrente (próximo `send_later` antes do post); depois de uma tentativa que não sai, responda com uma linha de status, nunca "No response requested"; e, se no fim do jogo o post ainda pedir aprovação sem resposta, não grave a trava, para a rodada das 0h51 publicar o placar.

## Desenho da sessão própria por jogo (01/12, desligado)

Em 28/11 o limite de uso da conta acabou no meio da noite e o jogo do Rockets ficou sem comentários e sem placar até o dia seguinte. O que mais gastava era a conversa principal, enorme, relendo tudo a cada conferência. Por isso **cada jogo roda numa sessão própria**, que começa vazia e só lê este arquivo (e o pós-jogo, no fim).

- **Rodada do dia** (tarefa "Motor Nação Sixers · ao vivo", id trig_01Y656kHSS63x6NYR3cwVPZh, todo dia às 10h47): vê na ESPN se o 76ers joga hoje. Não joga: termina em um minuto. Joga: grava o quadro do jogo, marca o próprio despertador para o início + 8 minutos e vira a sessão do jogo.
- **A corrente:** dentro da sessão do jogo, cada conferência marca a seguinte com `send_later` (a mensagem volta para a mesma sessão, que já leu este manual), no tempo que o `kit/relogio.py` der. Momentos, na ordem: `bola`, `meio1`, `q1`, `meio2`, `intervalo`, `meio3`, `q3`, `reta`, `clutch`, `fim`.
- **A guarda:** no início, a sessão marca também um despertador para o início + 2h40. Se a corrente estiver viva, ele termina na hora; se parou, retoma e garante o placar.
- **Redes de fora:** a rodada da 0h51 (posjogo.md) e a manhã seguinte cobrem o placar se a sessão do jogo falhar.
- Rodada automática não pode criar tarefa (`create_trigger` pede aprovação do Rodrigo: teste de 30/11). Ela pode usar `send_later`, que volta para a própria sessão (teste de 29/11). Tarefa de jogo avulsa (como a de 01/12) só se cria na conversa com o Rodrigo.

**O quadro do jogo:** `estado/aovivo.json`. Cada conferência grava e faz push; é o que a guarda, a rodada da 0h51 e a manhã leem.

```json
{"jogo": "76ers x Grizzlies", "data": "2026-12-01", "inicio": "21:00", "comentarios": true,
 "conferido": "2026-12-01 21:34", "proximo": "meio2", "url": 4,
 "placar": "Q1 0.0 76ers 31 x 27 Grizzlies", "saiu": {"bola": "21:08", "meio1": "21:21", "q1": "21:34"},
 "fim": false, "notas": ["21:08 bola subiu às 21:06"]}
```

## Placar ao vivo: só a ESPN, só pelos endereços do prompt

Nas sessões automáticas não existe `fetch_sports_data`, e o WebFetch só abre endereço que está no prompt da tarefa (teste de 29/11: o placar da ESPN abriu e veio certo; o link do box score, tirado da resposta, travou pedindo permissão). Por isso o prompt traz 10 endereços do placar da ESPN (`scoreboard?limit=60` a `69`, ou com `dates=AAAAMMDD` numa tarefa avulsa). São o mesmo placar: o número muda só porque o WebFetch guarda cada endereço por 15 minutos, e uma conferência com resposta guardada daria relógio velho. Use um diferente a cada conferência, em rodízio (`url` no quadro: use o seguinte, do 10 volte ao 1).

Pergunta do WebFetch (copie sempre igual):

> Jogo do Philadelphia 76ers neste JSON. Copie os valores, sem calcular nada, uma linha cada: 1) id do evento e date; 2) status.type.name, period e displayClock; 3) cada time: nome, se é mandante (homeAway), score e os pontos de cada quarto (linescores); 4) leaders de cada time: pontos, rebotes e assistências, com nome e valor; 5) statistics de cada time: fieldGoalPct, threePointFieldGoalsMade, threePointFieldGoalsAttempted, rebounds e assists.

- `date` vem em UTC: o horário de Brasília é 3 horas a menos.
- Os leaders são os da ESPN para o jogo todo: o cestinha deles é o cestinha de verdade.
- Resposta sem o jogo, com erro ou que não faz sentido (placar menor que o da conferência anterior, relógio do mesmo quarto subindo): tente o endereço seguinte uma vez; falhou de novo, `send_later` em 3 minutos e termine, sem postar.
- O placar sem data é o do dia nos Estados Unidos. Jogo que começa depois da meia-noite de Brasília ainda é do dia anterior lá; se em algum momento o jogo sumir da resposta, tente o endereço seguinte e anote no quadro.
- Se a sessão tiver `fetch_sports_data` (conversa no app), ele vale também: `scores` (nba, 76ers) para o relógio e `game_stats` para escrever. A lista de jogadores do `game_stats` pode vir cortada: só chame alguém de cestinha se a soma dos listados bater com o total do time, ou se os pontos dele forem maiores que os que faltam na lista.

## Rodada do dia

1. WebFetch no primeiro endereço do prompt. Sem jogo do 76ers que ainda vai começar ou está rolando: termine sem mensagem e sem mexer em nada. (O placar sem data é o do dia nos Estados Unidos: um jogo à meia-noite de Brasília aparece na rodada da véspera, e o despertador atravessa a noite.)
2. Joga: grave `estado/aovivo.json` novo (jogo com o mandante primeiro, data, inicio no horário de Brasília, `comentarios` true, `proximo` "bola", `url` 1, `fim` false), commit "ao vivo: [jogo] marcado" e push.
3. Marque dois despertadores com `send_later`, contando de agora: o início, para o horário do jogo + 8 minutos ("Ao vivo [jogo]: início. Siga a parte 'Início' em playbook/aovivo.md."), e a guarda, para o horário do jogo + 2h40 ("Ao vivo [jogo]: guarda. Siga a parte 'Guarda' em playbook/aovivo.md."). Jogo que já começou: vá direto ao "Início". Termine.

## Início

1. Se o quadro não é deste jogo (tarefa avulsa), grave-o como no passo 2 da rodada do dia, com `url` 0, e marque a guarda (passo 3 de lá).
2. Faça a primeira conferência (abaixo), momento `bola`.

## Cada conferência

1. **Repositório:** se `/home/claude/cartazes` sumiu (sessão retomada em outra máquina), prepare de novo como diz o prompt. `git pull -q`. Leia o quadro. `fim` true: termine.
2. **Placar:** WebFetch no endereço seguinte do rodízio, com a pergunta acima.
3. **Relógio:** `python3 kit/relogio.py --momento [proximo] --status [status.type.name] --quarto [period] --relogio [displayClock]`.
   - "esperar N": vá ao passo 6.
   - "passou": passe ao momento seguinte e rode de novo.
   - "agora": antes de escrever, rode o relógio para o momento seguinte e já marque esse despertador (passo 7), descontando 2 minutos. Assim a corrente não quebra se algo falhar no post.
   - Relógio parado igual ao da conferência anterior (pausa, revisão): `send_later` em 3 minutos.
4. **Já saiu?** Está em `saiu` no quadro, ou no X (`list_posts`, últimas 3 horas): passe ao seguinte.
5. **Escreva e publique** (partes "O texto" e "Os momentos"): `create_post` no X (canal 6af3664262b70b94b0e6d5e9), `mode` shareNow, `schedulingType` automatic, só texto (o intervalo vai com cartaz). O ao vivo é a única exceção à regra de nunca usar shareNow. Deu erro: tente uma vez de novo; falhou de novo, pule o momento.
6. **Grave o quadro:** `conferido` (data e hora de Brasília), `proximo`, `placar` desta conferência, `url`, o momento em `saiu` (se postou) e uma nota curta. Commit "ao vivo HH:MM" e push; se o push falhar, `git pull --rebase` e push de novo.
7. **Marque a próxima** (se ainda não marcou no passo 3): `send_later` com `delay_minutes` N e a mensagem "Ao vivo [jogo]: conferência do momento [m]. Siga 'Cada conferência' em playbook/aovivo.md." Termine.

## Guarda

Leia o quadro. `fim` true, ou `conferido` há menos de 20 minutos: termine sem mensagem. Senão a corrente parou: faça uma conferência pelo `proximo` (se o jogo acabou, é o fim de jogo) e siga a corrente normalmente.

## Fim de jogo

1. Trava: grave `rodadas.posjogo` = "AAAA-MM-DD HH:MM em andamento (ao vivo)" no registro e faça push, para a rodada da 0h51 não repetir.
2. Leia `playbook/LEIA-PRIMEIRO.md` (canais e formatos) e `playbook/posjogo.md`, e siga o pós-jogo a partir do placar. Os números vêm do placar da ESPN (leaders e statistics). No X, o placar sai com o cartaz, num post só, com shareNow. Instagram, story e TikTok seguem `posjogo.md` e o limite de feed do dia.
3. Depois: `fim` true no quadro, `rodadas.aovivo` no registro com o que saiu, push. Não marque mais nada.

**Segundos finais** (4º quarto com menos de 1 minuto): já faça o cartaz, o story e o carrossel do TikTok com o placar do momento, numa pasta fora do repositório, e confira de novo em 1 ou 2 minutos. Placar final igual: é só mover para `dias/` e publicar; mudou, refaça. Em 21/11 isso pôs o placar no ar 3 minutos depois do fim.

## O texto

- Até 240 caracteres (conte com python; emoji conta 2).
- Primeira linha: o momento e o placar, mandante primeiro ("Fim do 1º quarto em Orlando: Magic 24 x 30 76ers."). Diga sempre o momento real do placar que está dando.
- Depois, um destaque tirado do placar da ESPN: cestinha do 76ers com os números, a parcial do quarto (linescores), aproveitamento de três, rebotes, assistências, o duelo com o destaque do adversário.
- Escreva para quem não está vendo o jogo: nada de termo em inglês sem explicação nem tradução ao pé da letra (regra de 29/11 em LEIA-PRIMEIRO.md).
- Tom de torcedor: vibra quando vai bem, admite quando vai mal. Sem xingar ninguém, nem juiz, nem adversário.
- Cada comentário com abertura e destaque diferentes do anterior. Se o mesmo jogador está dominando, diga isso de outro jeito.
- No máximo 1 emoji. Sem hashtag, sem link, sem travessão.
- Pergunta curta para a torcida responder em alguns comentários, não em todos.
- Nunca invente: só número que veio do placar. Lesão durante o jogo não entra (ninguém confirmou). Dado que parece velho ou não bate: não poste.

## Os momentos

- **Bola ao alto:** uma linha com o que está em jogo (campanha, sequência, desfalque já noticiado no dia, Copa NBA). Se o jogo começou há mais de 6 minutos, já dê o primeiro placar ("Começou em Orlando: ..."). Não começou 25 minutos depois do horário: anote "atrasado" no quadro e confira a cada 5 minutos; adiado: anote, `fim` true, e termine.
- **Meio do 1º, do 2º e do 3º quarto** (`meio1`, `meio2`, `meio3`: uns 6 minutos no relógio, janela de 7 a 4): primeira linha com o relógio real e o placar ("6min no 2º quarto: 76ers 41 x 38 Bucks."). Depois, uma coisa que está acontecendo agora: a sequência desde a conferência anterior (compare com `placar` do quadro), quem está quente, um número de time que explica o momento. Se nada mudou, 2 linhas curtas bastam.
- **Fim do 1º quarto:** placar e o destaque do quarto.
- **Intervalo:** placar, cestinha de cada time e o que decidiu o 1º tempo, com o cartaz `placar` do intervalo num post só (`cartaz.py placar ... --contexto "Intervalo" --frase "..."`, salvo em `dias/AAAA-MM-DD/`, push e a URL raw do GitHub). No X, post com imagem tem ido melhor que só texto.
- **Fim do 3º quarto:** placar e o que o 3º quarto mudou (parcial do quarto).
- **Reta final** (4º quarto entre 6 e 2min30 para o fim): diferença de até 5 pontos é jogo de clutch; a campanha no clutch (registro `fios`) entra como apoio. Jogo resolvido: um comentário curto e honesto. Faltando menos de 2min30, pule para o `clutch`.
- **Clutch** (`clutch`: 4º quarto com 1min30 ou menos): só se a diferença for de até 5 pontos. Placar, o tempo que falta e quem está decidindo. Diferença maior com mais de 30 segundos: confira de novo em 2 minutos, porque o jogo pode apertar; senão, pule para o fim.
- **Em qualquer momento, puxe o assunto do dia** se ele aconteceu desde o último comentário: jogador do 76ers chegando a 30, 40 ou 50 pontos, sequência de 10 a 0 ou mais, virada no 4º quarto, estreia.
- **Prorrogação:** um comentário no fim do tempo normal e o fim de jogo depois.

## Limite

No máximo 10 comentários por jogo, fora o placar final (os 9 momentos e 1 de prorrogação). Eles não contam no limite de posts do X do dia. Varie: alguns de 2 linhas, um ou dois com pergunta curta e opções ("Quem decide hoje: Embiid ou Maxey?"), nunca a mesma abertura duas vezes seguidas.
