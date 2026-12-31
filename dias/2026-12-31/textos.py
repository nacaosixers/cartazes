T={}
H_IG="#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"
H_TT="#Sixers #76ers #NBABrasil #NBA #basquete"
T['x_edgecombe']="""VJ Edgecombe saiu de Suns x 76ers com dor nas costas. 🩹

Ele caiu de costas depois de uma falta flagrante de Devin Booker no último quarto. Segundo o técnico Nick Nurse, o raio-X deu negativo, e ele passa por nova avaliação hoje (Yahoo Sports e NBC Sports Philadelphia)."""
T['x_raiox']="""Raio-X de Suns 123 x 117 76ers: Jaylen Brown e Tyrese Maxey somaram 70 pontos. 🔎

O 76ers perdia por 14 no último quarto e virou para 111 x 110 (Inquirer). Mas, a 51 segundos do fim, Gillespie acertou de três e o Suns virou de novo (AP).

O que faltou?"""
T['ig_raiox']="""Raio-X de Suns 123 x 117 76ers: Jaylen Brown e Tyrese Maxey somaram 70 pontos. 🔎

Brown fez 36, o máximo dele na temporada, depois de ficar fora em Sacramento. Maxey fez 34, com 8 assistências (Inquirer). Sem LeBron e Embiid, foi pouco.

Arrasta para ver os outros números:
2. 70: os pontos da dupla
3. 14: a desvantagem no último quarto que o 76ers apagou, até virar para 111 x 110 (Inquirer e NBC Sports Philadelphia)
4. 51: os segundos que faltavam quando Collin Gillespie acertou de três e pôs o Suns na frente, 118 x 117 (AP). Booker fechou com outra
5. O que fica: a bola de três decidiu, o clutch agora é 15-2 e Edgecombe saiu com dor nas costas

Quem foi o melhor do 76ers: A) Jaylen Brown, B) Maxey ou C) ninguém, faltou defesa? Comenta a letra.

"""+H_IG
T['tt_raiox']="""Resultado 76ers ontem: Suns 123 x 117, em 3 números. Brown e Maxey fizeram 70, o 76ers apagou 14 de desvantagem e perdeu na bola de três a 51 segundos do fim. Quem foi o melhor: A) Brown, B) Maxey? Comenta a letra. """+H_TT
T['x_numero']="""22-12: o 76ers entra em 2027 em segundo no Leste. 📈

Atrás só do Celtics (24-8, ESPN). E o próximo adversário é o último da conferência: o Bucks, com 5-29 (Inquirer). Sexta, 22h de Brasília.

Onde o 76ers termina a temporada?"""
T['ig_numero']="""22-12: o 76ers entra em 2027 em segundo no Leste. 📈

Na classificação da ESPN, só o Celtics está na frente, com 24-8. E o ano novo começa contra o último colocado da conferência: o Bucks, com 5-29, segundo o Philadelphia Inquirer. É sexta, às 22h de Brasília, em Milwaukee.

Manda para o amigo que ainda não acredita neste 76ers.

Onde o 76ers termina: A) primeiro do Leste, B) segundo ou C) terceiro ou pior? Comenta a letra.

"""+H_IG
T['tt_numero']="""76ers 2027: o time entra no ano novo com 22-12, segundo do Leste, atrás só do Celtics. Sexta tem Bucks x 76ers, 22h. Onde o 76ers termina: A) primeiro, B) segundo ou C) terceiro ou pior? Comenta a letra. """+H_TT
T['x_reel']="""Adivinha quem é: 3 vezes MVP pelo 76ers. 🤔

A pista: em 1966-67, o time teve 68 vitórias e só 13 derrotas, a melhor campanha da NBA até então, e foi campeão (NBA.com).

Acertou antes do fim do vídeo?"""
T['ig_reel']="""Adivinha quem é: 3 vezes MVP pelo 76ers. 🤔

A pista: em 1966-67, o 76ers teve 68 vitórias e só 13 derrotas, a melhor campanha da história da NBA até então, e foi campeão, segundo a NBA.com. Três dos quatro prêmios de MVP da carreira dele vieram com a camisa da Filadélfia.

A resposta está no fim do vídeo.

Acertou: A) sim, de primeira, B) só na pista ou C) não fazia ideia? Comenta a letra.

"""+H_IG
T['tt_reel']="""Adivinha quem é: 3 vezes MVP pelo 76ers, com 68 vitórias e 13 derrotas em 1966-67. Acertou? Comenta antes de ver o fim. """+H_TT
if __name__=="__main__":
    import re
    for k,v in T.items():
        n=len(v)+len(re.findall(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',v))
        print(k,n,'X>280!' if k.startswith('x_') and n>280 else '', '—' in v or '–' in v)
