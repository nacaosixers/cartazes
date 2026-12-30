T={}
H_IG="#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"
H_TT="#Sixers #76ers #NBABrasil #NBA #basquete"
T['x_raiox']="""Raio-X de Kings 85 x 128 76ers: o Kings acertou só 32% dos arremessos e 9 de 36 de três (Inquirer). 🔎

O 1º quarto, ponto fraco do 76ers na temporada, terminou 33 x 11. E Dominick Barlow fez 22, o recorde dele no ano.

Foi a melhor defesa do 76ers na temporada?"""
T['ig_raiox']="""Raio-X de Kings 85 x 128 76ers: o Kings acertou só 32% dos arremessos. 🔎

Nas bolas de três foi ainda pior: 9 de 36, segundo Gina Mizell, do Philadelphia Inquirer. A vantagem do 76ers chegou a 51 pontos no último quarto (AP).

Arrasta para ver os outros números:
2. 32%: o aproveitamento do Kings
3. 33 x 11: o placar do 1º quarto, justamente o período em que o 76ers mais sofria na temporada
4. 22: os pontos de Dominick Barlow, recorde dele no ano, com 10 de 15 nos arremessos
5. O que fica: 3 vitórias em 3 jogos na viagem, depois do 1-6 antes do Natal, e o Suns hoje

Quem foi o melhor do jogo: A) LeBron, B) Barlow ou C) a defesa inteira? Comenta a letra.

"""+H_IG
T['tt_raiox']="""Resultado 76ers ontem: Kings 85 x 128, em 3 números. O Kings acertou só 32% dos arremessos, o 1º quarto foi 33 x 11 e Barlow fez 22. Quem foi o melhor: A) LeBron, B) Barlow ou C) a defesa? Comenta a letra. """+H_TT
T['x_prejogo']="""Hoje tem 76ers: Suns x 76ers, às 23h de Brasília, no NBA League Pass. 🏀

Segundo jogo em duas noites, depois dos 128 x 85 em Sacramento. O 76ers tem 22-11 e 11-5 fora; o Suns, 16-16, está sem Dillon Brooks e Mark Williams (ESPN). Jaylen Brown é dúvida."""
T['ig_prejogo']="""Hoje tem 76ers: Suns x 76ers, às 23h de Brasília, no NBA League Pass. 🏀

É o segundo jogo em duas noites: ontem o 76ers atropelou o Kings por 128 x 85. Agora tem 22-11, com 11-5 fora de casa. O Suns tem 16-16 e joga sem Dillon Brooks (joelho), Koa Peat (tornozelo) e Mark Williams (ombro), segundo a ESPN. Jaylen Brown (coxa) é dúvida.

Arrasta: a dúvida sobre LeBron e Embiid, o confronto em números e o palpite.

Seu palpite: quanto termina? Comenta o placar. Depois do jogo, a gente vê quem chegou mais perto.

"""+H_IG
T['tt_prejogo']="""Onde assistir 76ers hoje: Suns x 76ers, 23h de Brasília, NBA League Pass. Segundo jogo em duas noites: LeBron e Embiid jogaram ontem. Quem descansa: A) LeBron, B) Embiid, C) os dois ou D) nenhum? Comenta a letra. """+H_TT
T['x_manchete']="""LeBron e Embiid jogaram ontem em Sacramento. E hoje, em Phoenix? 🩹

Gina Mizell, do Philadelphia Inquirer, lembra: nesta temporada, nenhum dos dois jogou duas noites seguidas. É o controle de carga que o 76ers faz com os dois.

Quem você poupava?"""
T['x_comparativo']="""Suns x 76ers em números: 22 vitórias contra 16. 📊

O 76ers tem 11-5 fora de casa; o Suns, 8-9 em Phoenix. E o 76ers dá 4,7 tocos por jogo, contra 3,7 do Suns (ESPN).

O cansaço do segundo jogo seguido pesa mais que isso?"""
T['x_2001']="""2001: 25 anos. Em 22/2/2001, o 76ers tinha a melhor campanha da NBA e mesmo assim trocou. 🔁

Theo Ratliff, com o punho quebrado, Kukoc, Nazr Mohammed e Pepe Sanchez foram para o Hawks. Veio Dikembe Mutombo, e o time foi à final (ESPN e NBA.com).

Hoje: o 76ers busca outro pivô?"""
T['x_reel']="""LeBron James faz 42 anos hoje. 🎂

E chegou ao aniversário com recorde: o triplo-duplo de ontem (16 pontos, 10 rebotes e 11 assistências) foi o mais velho da história da NBA, aos 41 anos e 364 dias. Ele quebrou a própria marca, de 25/11 (AP).

Até quando ele joga?"""
T['ig_reel']="""LeBron James faz 42 anos hoje. 🎂

Na véspera do aniversário, em Sacramento, ele fez 16 pontos, 10 rebotes e 11 assistências em 23 minutos, e nem jogou o último quarto. Foi o triplo-duplo mais velho da história da NBA: 41 anos e 364 dias. A marca anterior também era dele, de 25/11, contra o Heat, segundo a AP. Antes de LeBron, o recorde era de Karl Malone, com 40 anos.

Hoje tem Suns x 76ers, às 23h de Brasília.

Manda para o amigo que diz que LeBron já passou da hora.

Até quando ele joga: A) até os 43, B) até os 45 ou C) para sempre? Comenta a letra.

"""+H_IG
T['tt_reel']="""LeBron faz 42 anos hoje e chegou com recorde: o triplo-duplo mais velho da história da NBA, ontem, em Sacramento. Até quando ele joga: A) 43, B) 45 ou C) para sempre? Comenta a letra. Hoje tem Suns x 76ers, 23h. """+H_TT
T['x_aquecimento']="""Falta 1 hora: Suns x 76ers, 23h de Brasília. ⏰

O 76ers (22-11) vem de 3 vitórias seguidas na viagem e joga pela segunda noite seguida. Jaylen Brown (coxa) é dúvida, segundo a ESPN.

Palpite da Nação (opinião): 76ers 112 x 108. Os comentários ao vivo saem aqui."""
if __name__=="__main__":
    import re
    for k,v in T.items():
        n=len(v)+len(re.findall(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',v))
        print(k,n,'X>280!' if k.startswith('x_') and n>280 else '', '—' in v or '–' in v)
