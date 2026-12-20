T={}
T['x_agenda']="""Agenda do 76ers: 6 dos próximos 7 jogos são fora da Filadélfia. 🗓️

Segunda, 21h de Brasília: Hornets x 76ers. Na quarta, Rockets em casa. Na sexta, Natal contra o Lakers de LeBron, 19h de Brasília (ESPN).

Qual jogo você não perde?"""
T['ig_agenda']="""Agenda do 76ers: 6 dos próximos 7 jogos são fora da Filadélfia. 🗓️

Segunda: Hornets x 76ers, 21h de Brasília
Quarta: 76ers x Rockets, 21h30
Sexta, Natal: Lakers x 76ers, 19h
Domingo: Clippers x 76ers, 23h
Depois: Kings, Suns, Bucks e Hawks

Horários de Brasília, pela agenda da ESPN. Longe de casa, o 76ers está 8-4 na temporada.

Qual jogo você não perde: A) Lakers no Natal, B) Rockets em casa ou C) Clippers? Comenta a letra.

#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"""
T['x_embiid']="""Neste dia, em 2023: Joel Embiid fez 51 pontos e 12 rebotes, e o 76ers bateu o Timberwolves por 127 x 113. 🔥

Foi o 12º jogo seguido dele com 30 pontos e 10 rebotes, a maior sequência desde 1976 (NBA.com e AP).

Melhor noite dele: os 51 ou os 70?"""
T['ig_embiid']="""Neste dia, em 2023, Joel Embiid fez 51 pontos e 12 rebotes contra o Timberwolves, que liderava o Oeste. 🔥

O 76ers venceu por 127 x 113. Foi o 12º jogo seguido de Embiid com pelo menos 30 pontos e 10 rebotes, a maior sequência da NBA desde a fusão com a antiga liga ABA, em 1976 (NBA.com e AP). Maxey fez mais 35.

Manda para o amigo que diz que Embiid não decide.

Qual foi a melhor noite dele: A) 51 contra o Timberwolves, em 2023, ou B) 70 contra o Spurs, em 2024? Comenta a letra.

#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"""
T['x_simons']="""Anfernee Simons explicou a fase ruim do 76ers: as vitórias apertadas escondiam problemas, que agora estão sendo resolvidos, contou Chris Hine, do Inquirer. 🗣️

Maxey: "Nunca nos dividimos." LeBron disse que a união do grupo não mudou nas 4 derrotas.

O 76ers voltou?"""
T['ig_simons']="""Anfernee Simons explicou a fase ruim do 76ers: enquanto o time ganhava jogos apertados, deixou partes do jogo de lado, e isso apareceu nas 4 derrotas seguidas. "Estamos resolvendo agora", disse ele a Chris Hine, do Inquirer. 🗣️

Maxey lembrou um conselho do ex-técnico John Calipari, "não solta a corda", e disse que o grupo nunca se dividiu. LeBron James disse que a união não mudou nem na sequência de derrotas. Jaylen Brown viu os mais novos com ainda mais atenção nos detalhes.

O 76ers voltou: A) Sim, foi só uma fase, ou B) Ainda preocupa? Comenta a letra.

#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"""
T['x_saldo']="""76ers 19-9 sofrendo mais pontos do que marcou: o saldo é de menos 25. 🤯

Segundo Neil Paine e a CBS Sports, nenhum time da história tinha vencido 18 dos 27 primeiros jogos com saldo negativo. O segredo: 14-1 nos jogos apertados.

Sorte ou mérito?"""
T['ig_saldo']="""76ers 19-9 sofrendo mais pontos do que marcou. 🤯

Saldo: menos 25 pontos em 28 jogos. Segundo Neil Paine e Brad Botkin, da CBS Sports, nenhum time da história tinha vencido 18 dos 27 primeiros jogos com saldo negativo. As derrotas foram largas e as vitórias, apertadas: 14-1 nos jogos decididos no fim, com até 5 pontos de diferença nos 5 minutos finais (Inquirer e NBC Sports Philadelphia).

Isso é A) sorte ou B) mérito? Comenta a letra.

#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"""
T['tt_saldo']="""76ers 19-9 com saldo negativo: nenhum time tinha vencido 18 dos 27 primeiros jogos assim (Neil Paine e CBS Sports). O segredo é o 14-1 nos jogos apertados. Sorte ou mérito? Comenta a letra: A) Sorte B) Mérito #Sixers #76ers #NBABrasil #NBA #basquete"""
T['tt_embiid']="""Você sabia? Neste dia, em 2023, Joel Embiid fez 51 pontos e 12 rebotes no Timberwolves (NBA.com e AP). Melhor Embiid: A) 51 em 2023 ou B) 70 em 2024? Comenta a letra #Sixers #76ers #NBABrasil #NBA #basquete"""
if __name__=='__main__':
  for k,v in T.items():
    n=sum(2 if ord(c)>0x2000 else 1 for c in v)
    print(k,n, 'TRAVESSAO!' if '—' in v or '–' in v else '')
