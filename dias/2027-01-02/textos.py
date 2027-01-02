T={}
H_IG="#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"
H_TT="#Sixers #76ers #NBABrasil #NBA #basquete"
T['x_raiox']="""Raio-X de Bucks 101 x 113 76ers: no último quarto, o Bucks acertou só 1 de 14 bolas de três. 🔎

Perdendo por 104 x 101, errou três chances de empate, e o 76ers fechou com 9 a 0 (AP). Brown, Maxey, Embiid e LeBron fizeram 101 dos 113 (NBC Sports Philadelphia).

Quem decidiu?"""
T['ig_raiox']="""Raio-X de Bucks 101 x 113 76ers: no último quarto, o Bucks acertou só 1 de 14 bolas de três. 🔎

O jogo estava 104 x 101 a uns 2 minutos do fim. O Bucks teve três chances de empatar de três e errou todas. Aí Maxey fez a cesta com falta, a 1min34, e começou uma corrida de 9 a 0 que fechou o placar (AP).

Arrasta para ver os outros números:
2. 1 de 14: a bola de três do Bucks no último quarto
3. 9 a 0: a corrida final
4. 101: os pontos de Brown, Maxey, Embiid e LeBron, dos 113 do time; o banco fez 12 (Inquirer e NBC Sports Philadelphia)
5. O que fica: Brown fez 11 pontos seguidos no último quarto, o rebote de defesa falhou (14 de ataque do Bucks, 23 pontos de segunda chance) e segunda tem Hawks

Quem decidiu: A) Jaylen Brown, B) Maxey ou C) a defesa no fim? Comenta a letra.

"""+H_IG
T['tt_raiox']="""Resultado 76ers ontem: Bucks 101 x 113, em 3 números. O Bucks acertou 1 de 14 de três no último quarto, o 76ers fechou com 9 a 0 e os quatro astros fizeram 101 pontos. Quem decidiu: A) Brown, B) Maxey? Comenta a letra. """+H_TT
T['x_numero']="""9.000: Tyrese Maxey passou a marca de pontos na carreira em Milwaukee (NBC Sports Philadelphia). 📈

São 422 jogos, com média de 21,4 pontos (StatMuse). E ele já é o maior em bolas de três da história do 76ers, à frente de Allen Iverson.

Maxey já é top 5 do time?"""
T['ig_numero']="""9.000: Tyrese Maxey passou a marca de pontos na carreira nesta sexta, em Milwaukee, segundo a NBC Sports Philadelphia. 📈

Foram 422 jogos, com média de 21,4 pontos, pelas contas do StatMuse. E ele já é o maior em bolas de três da história do 76ers: passou Allen Iverson em fevereiro de 2026 (CBS e AP).

Manda para o amigo que ainda acha que o Maxey é só rápido.

Maxey já está no top 5 da história do 76ers: A) já está, B) ainda não ou C) vai estar? Comenta a letra.

"""+H_IG
T['x_reel']="""O 76ers voltou da estrada com 4 vitórias em 5 jogos. 🧳

Lakers no Natal, Clippers, Kings e Bucks. Só o Suns ganhou (AP). Campanha: 23-12. Segunda tem Hawks, 21h de Brasília, em casa.

Qual vitória foi a melhor: A) Natal, B) Clippers ou C) Bucks?"""
T['ig_reel']="""O 76ers voltou da estrada com 4 vitórias em 5 jogos. 🧳

A viagem começou no Natal, com vitória sobre o Lakers, passou pelo 119 x 117 no Clippers e pelos 43 pontos de vantagem em Sacramento, teve a derrota no Suns e terminou com 113 x 101 em Milwaukee (AP). Campanha: 23-12.

Segunda tem 76ers x Hawks, às 21h de Brasília, na Filadélfia.

Qual vitória foi a melhor: A) Natal no Lakers, B) Clippers ou C) Bucks? Comenta a letra.

"""+H_IG
T['tt_viagem']="""76ers 4-1 na viagem: Lakers, Clippers, Kings e Bucks, só o Suns ganhou. Campanha 23-12 e segunda tem Hawks, 21h. Qual foi a melhor: A) Natal, B) Clippers ou C) Bucks? Comenta a letra. """+H_TT
T['tt_maxey']="""Adivinha quem é: 9.000 pontos na carreira, marca que ele passou nesta sexta contra o Bucks. Acertou? Comenta antes de ver o fim. """+H_TT
if __name__=="__main__":
    import re
    for k,v in T.items():
        n=len(v)+len(re.findall(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',v))
        print(k,n,'X>280!' if k.startswith('x_') and n>280 else '', '—' in v or '–' in v)
