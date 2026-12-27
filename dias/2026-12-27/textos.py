T={}
H_IG="#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"
H_TT="#Sixers #76ers #NBABrasil #NBA #basquete"
T['x_agenda']="""Agenda do 76ers: 3 dos próximos 4 jogos são contra as 3 piores campanhas da NBA. 🗓️

Hoje, 23h de Brasília: Clippers x 76ers. Depois, Kings na madrugada de quarta e Bucks no dia 1º, com o Suns no meio (classificação da ESPN).

Hora de embalar?"""
T['ig_agenda']="""Agenda do 76ers: 3 dos próximos 4 jogos são contra as 3 piores campanhas da NBA. 🗓️

Hoje: Clippers x 76ers, 23h de Brasília
Quarta, 0h: Kings x 76ers
Quarta, 23h: Suns x 76ers
Sexta, 1º de janeiro, 22h: Bucks x 76ers
Depois, de volta à Filadélfia: Hawks, Thunder e Heat

Kings, Bucks e Clippers têm as três piores campanhas da liga, pela classificação da ESPN. Horários de Brasília.

Quantas vitórias nesses 4 jogos: A) 4, B) 3 ou C) 2 ou menos? Comenta a letra.

"""+H_IG
T['x_prejogo']="""Hoje tem 76ers: Clippers x 76ers, 23h de Brasília, no NBA League Pass. 🏀

Joel Embiid (tornozelo) é improvável, segundo o PhillyVoice. O Clippers tem 6-24 e perdeu ontem para o Grizzlies por 122 x 100 (CBS Sports). O 76ers tem 20-11.

Quem decide hoje?"""
T['ig_prejogo']="""Hoje tem 76ers: Clippers x 76ers, 23h de Brasília, no NBA League Pass. 🏀

Joel Embiid, com uma entorse no tornozelo, aparece como improvável e deve perder o quarto jogo seguido, segundo Adam Aaronson, do PhillyVoice. A boa notícia: ele já não usa a bota ortopédica e deve seguir com o time pelos 5 jogos da viagem.

Do outro lado, o Clippers tem 6-24, jogou ontem e perdeu em casa para o Grizzlies por 122 x 100 (CBS Sports). O 76ers chega com 20-11, segundo do Leste, depois da vitória sobre o Lakers no Natal.

Arrasta para ver os números.

Seu palpite: quanto termina? Comenta o placar, e depois do jogo a gente vê quem chegou mais perto.

"""+H_IG
T['tt_carrossel']="""Onde assistir 76ers hoje: Clippers x 76ers, 23h de Brasília, no NBA League Pass. O 76ers tem 20-11; o Clippers, 6-24. Embiid é improvável. Seu palpite: quanto termina? Comenta o placar. """+H_TT
T['x_filadelfia']="""Joel Embiid deve perder o 4º jogo seguido, mas há um sinal bom. 🩹

Adam Aaronson, do PhillyVoice: ele aparece como improvável contra o Clippers, mas já não usa a bota ortopédica e deve seguir com o time pelos 5 jogos da viagem.

Volta contra o Kings ou o Suns?"""
T['x_comparativo']="""Clippers x 76ers em números: o 76ers tem 20-11 e é o 2º do Leste; o Clippers tem 6-24 e é o 14º do Oeste. 📊

O Clippers faz 108,3 pontos por jogo e sofre 115,8. O 76ers faz 110,8 e sofre 112,1 (classificação da ESPN).

Vitória com folga hoje?"""
T['ig_1976']="""Você sabia? O 76ers e o Clippers só se enfrentaram uma vez nos playoffs, e o jogo decisivo acabou por 1 ponto. 🏀

Foi em 1976, quando o Clippers ainda se chamava Buffalo Braves (o time só virou Clippers em 1978, ao se mudar para San Diego). Na primeira rodada, a série melhor de 3 foi para o jogo decisivo, na Filadélfia: Braves 124 x 123. Bob McAdoo fez 34 pontos; pelo 76ers, Fred Carter fez 32 e Doug Collins, 25 (Basketball-Reference e StatMuse).

O reencontro é hoje, às 23h de Brasília.

E hoje, quem vence: A) 76ers fácil, B) 76ers no sufoco ou C) Clippers? Comenta a letra.

"""+H_IG
T['x_reel']="""Maxey em LA? Lembra dessa noite. 🎯

Em 2/2/2026, no ginásio do Clippers, Tyrese Maxey fez 29 pontos com 7 bolas de três, e o 76ers venceu por 128 x 113 (AP e ESPN).

Hoje, 23h de Brasília. Quantas de três ele acerta?"""
T['ig_reel']="""Maxey em LA? Lembra dessa noite. 🎯

Em 2 de fevereiro de 2026, no Intuit Dome, o ginásio do Clippers, Tyrese Maxey fez 29 pontos com 7 bolas de três, e o 76ers venceu por 128 x 113. Dominick Barlow fez 26 pontos e 16 rebotes naquela noite (AP e ESPN).

Antes do Natal, Maxey acertava só 20% de três em dezembro, segundo Kris Rhim, da ESPN. Hoje ele volta ao mesmo ginásio, às 23h de Brasília.

Manda para o amigo que acha que o Maxey perdeu a mira.

Quantas de três ele acerta hoje: A) poucas, B) 3 a 5 ou C) 6 ou mais? Comenta a letra.

"""+H_IG
T['tt_reel']="""Da última vez no ginásio do Clippers, Maxey fez 29 pontos com 7 bolas de três: 76ers 128 x 113, em fevereiro (AP e ESPN). O reencontro é hoje, 23h de Brasília. Quantas de três ele acerta? Comenta a letra: A) poucas B) 3 a 5 C) 6 ou mais """+H_TT
T['x_aquecimento']="""Falta 1 hora: Clippers x 76ers, 23h de Brasília. ⏰

O 76ers (20-11) vem da vitória no Natal e deve jogar de novo sem Embiid, segundo o PhillyVoice. O Clippers (6-24) jogou ontem e perdeu por 22.

Palpite da Nação (opinião): 76ers por 12. Comentários ao vivo aqui."""

if __name__=='__main__':
    import re
    def xlen(s):
        n=0
        for ch in s:
            n+=2 if ord(ch)>0x2000 else 1
        return n
    for k,v in T.items():
        if '—' in v or ' – ' in v: print('TRAVESSAO', k)
        if k.startswith('x_'): print(k, xlen(v))
