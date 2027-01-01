# Turno do radar (12h51 e 17h51)

Rodada curta, atrás de novidade. Leia antes `LEIA-PRIMEIRO.md`, `fontes.md` e `pautas.md` (gancho e fato não podem repetir o que já saiu hoje no mesmo canal).

0. **Vigia:** leia `estado/registro.json`. Se `rodadas.manha` não tem a data de hoje (a manhã e o vigia não rodaram), siga `vigia.md` a partir do passo 3, faça o dia e termine: o radar desta rodada fica para a próxima. Se tem, grave `rodadas.radar` = "AAAA-MM-DD HH:MM" e siga.

1. **Prepare:** `get_account`, `list_posts` de hoje (X, Instagram e TikTok) e `estado/registro.json`.

2. **Varra as fontes locais** (Inquirer, PhillyVoice, NBC Sports Philadelphia, Liberty Ballers, Sixers Wire, Crossing Broad, nba.com/sixers/news) e as nacionais, só o que saiu desde a última rodada. Número novo de um fio da temporada (pautas.md): atualize `fios`; só vira pauta se chegou a um marco. Descarte o que já está no registro.

   - **Acompanhamento Draymond Green (pedido do Rodrigo em 29/12):** em toda rodada (manhã e radar), busque "Draymond Green buyout Wizards 76ers". Se ele for liberado pelo Wizards, trocado de novo ou assinar com alguém, ou se uma fonte forte (Shams Charania, The Athletic, Inquirer, PhillyVoice, NBC Sports Philadelphia, o time ou a liga) ligar o 76ers a ele com interesse ou conversa de verdade, trate como notícia urgente fora do limite de 2 pautas: X, Instagram e TikTok, 15 minutos depois do currentTime, com a classificação certa (NOTÍCIA ou RUMOR, "segundo [nome], do [veículo]"). Opinião e especulação sem fato novo não contam. O que já saiu está em `noticias` (fio de 29/12 no X; em 30/12, 21h02, rumor nos três canais: 76ers e Celtics são os favoritos dele, segundo Aldridge, e Charania põe 76ers, Lakers e Celtics na frente; em 31/12, 21h31, notícia só no X: troca oficializada, Draymond é do Wizards, que não planeja liberá-lo (Robbins, The Athletic) e pode trocá-lo até 11/02; ele tem permissão para ficar longe do time (Charania); não repita nada disso). Quando o destino dele for definido, apague este item.

3. **Escolha no máximo 2 pautas** que valem post: frase forte, bastidor, lesão, troca, novidade de treino, detalhe tático contado por quem acompanha o time (o que o técnico mudou, quem treinou, quem ganhou minutos), ou a leitura da imprensa local sobre o próximo jogo (Na Filadélfia, com o nome do jornalista). Se nada vale, pule para o passo 7.

4. **Para cada pauta:** abra a matéria, classifique (NOTÍCIA, RUMOR ou OPINIÃO), faça o cartaz (`direto` para citação, `manchete` para o resto, `lista` para "Prancheta": 3 pontos táticos ou de treino), texto do X e legenda do Instagram. Agende direto, sem rascunho: no X, 15 minutos depois do currentTime (a segunda pauta 1 hora depois); no Instagram, no próximo horário livre respeitando 90 minutos entre posts do feed e o limite de 4 por dia, de preferência como carrossel (o cartaz e uma foto com a pergunta); se o feed do dia estiver cheio, como story, com uma pergunta escrita na arte. Notícia urgente (lesão ou troca confirmada pelo time ou por Shams Charania): também no TikTok, como foto única feita com `story.py`, 15 minutos depois. Siga a lista de "Nunca publique" do LEIA-PRIMEIRO.

5. **Aquecimento:** em dia de jogo, se o relatório de lesões mudou desde a manhã (alguém saiu ou voltou), corrija o texto do aquecimento agendado no X com `edit_post`.

6. **Só no turno das 17h51:**
   - Se o 76ers jogou à tarde, o jogo acabou e o pós-jogo ainda não saiu: faça o pacote completo dos passos 4 e 5 do `posjogo.md` (cartaz no X e no Instagram, vídeo curto no TikTok e story), agendado para 15 minutos depois do currentTime. Em 15/11 o radar só fez X e Instagram e o TikTok ficou sem placar.
   - Se há jogo hoje à noite: atualize a cola do jogo com o relatório de lesões mais recente e a provável escalação, se publicada.

7. **Feche:** se nada mudou, termine sem mexer na central e sem mensagem. Se mudou, atualize registro e central. Mensagem ao Rodrigo só em caso de erro.
