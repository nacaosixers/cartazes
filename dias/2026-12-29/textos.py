T={}
H_IG="#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"
H_TT="#Sixers #76ers #NBABrasil #NBA #basquete"
T['x_prejogo']="""Hoje tem 76ers: Kings x 76ers, à meia-noite de Brasília (virada para quarta), no NBA League Pass. 🏀

Embiid (tornozelo) e LeBron (lombar) são dúvida no relatório da NBA. O Kings tem 4-26 e só 2 vitórias em 17 jogos em casa (AP). O 76ers tem 21-11.

Quem decide?"""
T['ig_prejogo']="""Hoje tem 76ers: Kings x 76ers, à meia-noite de Brasília, na virada de terça para quarta, no NBA League Pass. 🏀

Joel Embiid (controle do tornozelo) e LeBron James (controle da lombar) aparecem como dúvida no relatório oficial de lesões. É o primeiro de dois jogos em noites seguidas: na quarta tem Suns x 76ers, e Adam Aaronson, do PhillyVoice, espera que Embiid descanse em um dos dois.

Do outro lado, o Kings tem a pior campanha do Oeste, 4-26, e só venceu 2 dos 17 jogos em casa (AP). Keegan Murray está fora. O 76ers chega com 21-11, segundo do Leste.

Arrasta para ver os números.

Seu palpite: quanto termina? Comenta o placar, e depois do jogo a gente vê quem chegou mais perto.

"""+H_IG
T['tt_carrossel']="""Onde assistir 76ers hoje: Kings x 76ers, meia-noite de Brasília, no NBA League Pass. O 76ers tem 21-11; o Kings, 4-26. Embiid e LeBron são dúvida. Seu palpite: quanto termina? Comenta o placar. """+H_TT
T['x_filadelfia']="""Embiid ou LeBron: um dos dois deve descansar nesta viagem. 🩹

Adam Aaronson, do PhillyVoice, espera folga de Embiid hoje ou quarta, contra o Suns. São os únicos jogos em noites seguidas até a 2ª metade de janeiro. Os dois aparecem como dúvida para hoje.

Quem você poupa?"""
T['x_comparativo']="""Kings x 76ers em números: 21-11 contra 4-26. 📊

Nos últimos 10 jogos, o 76ers ganhou 4 e o Kings, 2. O 76ers acerta 46,1% dos arremessos; o Kings, 44,9%, e deixa o adversário acertar 48,3% (ESPN e AP).

Vitória com folga?"""
T['x_reel']="""Edgecombe em Sacramento? Lembra dos 38. 🔥

Em 19/3/2026, VJ Edgecombe fez 38 pontos e 11 assistências, e o 76ers venceu o Kings por 139 x 118 (AP e Deadspin).

Hoje, à meia-noite de Brasília. Quem decide desta vez?"""
T['ig_reel']="""Edgecombe em Sacramento? Lembra dos 38. 🔥

Em 19 de março de 2026, no ginásio do Kings, VJ Edgecombe, ainda calouro, fez 38 pontos e 11 assistências, o recorde da carreira dele naquela época. Justin Edwards fez 32, com 7 bolas de três, e o 76ers venceu por 139 x 118 (AP e Deadspin).

O 76ers volta a Sacramento hoje, à meia-noite de Brasília.

Manda para o amigo que ainda não conhece o Edgecombe.

Quem decide hoje: A) Maxey, B) Edgecombe ou C) Embiid? Comenta a letra.

"""+H_IG
T['ig_barkley']="""Adivinha quem é: escolha 5 do draft de 1984 e líder da NBA em rebotes em 1986-87, com 14,6 por jogo. 🤔

Assiste até o fim para ver a resposta, e comenta antes se você acertou.

Qual lenda do 76ers você quer ver aqui depois: A) Wilt Chamberlain, B) Maurice Cheeks ou C) Andrew Toney? Comenta a letra.

"""+H_IG
T['x_vitrine']="""Adivinha quem é: ele previu o título do 76ers e acertou. 🏆

Antes dos playoffs de 1983, disse "fo, fo, fo": três varridas. O 76ers foi 12-1 e campeão. Na temporada, 15,3 rebotes por jogo e MVP (NBA.com e Wikipedia).

Acertou? Responde antes do fim do vídeo."""
T['ig_vitrine']="""Adivinha quem é: ele previu o título do 76ers e acertou. 🏆

Antes dos playoffs de 1983, prometeu "fo, fo, fo", ou seja, "four, four, four": três varridas seguidas. Quase: o 76ers perdeu um único jogo, para o Bucks, e foi campeão com 12-1, varrendo o Lakers na final.

Naquela temporada, a primeira dele na Filadélfia, foram 24,5 pontos e 15,3 rebotes por jogo, MVP da temporada e MVP das finais (NBA.com e Wikipedia).

Assiste até o fim para ver a resposta.

Quem foi o maior pivô da história do 76ers: A) Wilt Chamberlain, B) Moses Malone ou C) Joel Embiid? Comenta a letra.

"""+H_IG
T['tt_vitrine']="""Adivinha quem é: previu o título do 76ers em 1983 e acertou, com 12-1 nos playoffs. Acertou? Comenta antes de ver o fim. Segue a Nação para conhecer o 76ers. """+H_TT
T['x_aquecimento']="""Falta 1 hora: Kings x 76ers, meia-noite de Brasília. ⏰

O 76ers (21-11) vem de vitória em Los Angeles. Embiid e LeBron são dúvida no relatório da NBA. O Kings (4-26) ganhou 2 dos últimos 10 (AP).

Palpite da Nação (opinião): 76ers por 14. Comentários ao vivo aqui."""

if __name__=='__main__':
    def xlen(s):
        return sum(2 if ord(ch)>0x2000 else 1 for ch in s)
    for k,v in T.items():
        if '—' in v or ' – ' in v: print('TRAVESSAO', k)
        if k.startswith('x_'): print(k, xlen(v))
