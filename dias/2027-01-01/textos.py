T={}
H_IG="#Sixers #76ers #NBABrasil #NBA #Philadelphia76ers"
H_TT="#Sixers #76ers #NBABrasil #NBA #basquete"
T['x_prejogo']="""Hoje tem 76ers: Bucks x 76ers, às 22h de Brasília, no NBA League Pass. 🏀

Último jogo da viagem. O Bucks (5-30) perdeu os 12 últimos; o 76ers (22-12) venceu os 2 duelos do ano. LeBron e Embiid voltam; Edgecombe (costas) é dúvida (Inquirer)."""
T['ig_prejogo']="""Hoje tem 76ers: Bucks x 76ers, às 22h de Brasília, no NBA League Pass. 🏀

É o último jogo da viagem de cinco, em Milwaukee. O Bucks tem 5-30, a pior campanha do Leste, e perdeu os 12 últimos jogos; ontem levou 128 x 111 do Hawks. O 76ers (22-12, segundo do Leste) ganhou os dois jogos contra eles no ano: 127 x 116 e 132 x 129.

LeBron e Embiid, poupados em Phoenix, estão fora do relatório de lesões. VJ Edgecombe (pancada nas costas) e Kentavious Caldwell-Pope (dedo do pé) são dúvida, segundo o Philadelphia Inquirer.

Arrasta: o confronto em números, a decisão da NBA sobre a falta de Booker e o palpite.

Seu palpite: quanto termina? Comenta o placar. Depois do jogo, a gente vê quem chegou mais perto.

"""+H_IG
T['tt_prejogo']="""Onde assistir 76ers hoje: Bucks x 76ers, 22h de Brasília, NBA League Pass. O Bucks perdeu 12 seguidos e o 76ers venceu os 2 duelos do ano. Quanto termina? Comenta o placar. """+H_TT
T['x_manchete']="""NOTÍCIA: a NBA deu razão a Nick Nurse. A falta de Devin Booker em VJ Edgecombe virou flagrante 2, a falta dura que expulsa na hora. 🟥

Marcada assim no jogo, Booker sairia a 5min38 do fim; ele fez mais 8 pontos depois (Inquirer e Chris Haynes).

Tarde demais?"""
T['x_fb']="""From Brazil 🇧🇷: 41 years and 364 days.

That's how old LeBron James was when he posted the oldest triple-double in NBA history this week: 16 points, 10 rebounds and 11 assists in a 128-85 win in Sacramento.

Happy 2027, @sixers. Now, Milwaukee."""
T['ig_fb']="""From Brazil 🇧🇷: 41 years and 364 days.

That's how old LeBron James was when he posted the oldest triple-double in NBA history this week: 16 points, 10 rebounds and 11 assists in 23 minutes, in a 128-85 win in Sacramento (AP). He broke his own record, set on Nov. 25.

Happy 2027, @sixers. Greetings from your fans in Brazil.

Em português: aos 41 anos e 364 dias, LeBron fez o triplo-duplo mais velho da história da NBA. É o nosso recado de Ano Novo para o 76ers, em inglês, para a Filadélfia ler.

Qual foi o melhor momento do 76ers em 2026: A) o triplo-duplo de LeBron, B) o começo de 14-3 ou C) o Natal contra o Lakers? Comenta a letra.

"""+H_IG
T['x_comparativo']="""Bucks x 76ers em números: 22 vitórias contra 5. 📊

O Bucks não venceu nenhum dos últimos 10 jogos (ESPN) e chegou a 12 derrotas seguidas ontem. O 76ers ganhou 4 dos últimos 10.

Vitória com folga ou armadilha?"""
T['x_reel']="""76ers x Bucks já valeu vaga na final da NBA. 🏆

Em 3/6/2001, no jogo 7 da final do Leste, Allen Iverson fez 44 pontos no 108 x 91. Era a primeira final do 76ers desde 1983 (UPI e KYW).

Hoje, 22h: quem decide? A) Maxey B) Embiid C) LeBron"""
T['ig_reel']="""76ers x Bucks já valeu vaga na final da NBA. 🏆

Foi em 3 de junho de 2001, no jogo 7 da final do Leste, na Filadélfia. Allen Iverson fez 44 pontos, com 17 de 33 nos arremessos, e o 76ers venceu por 108 x 91. Era a primeira final da NBA do 76ers desde 1983, 18 anos depois, segundo a UPI e a rádio KYW. Na final, o adversário foi o Lakers.

Hoje tem Bucks x 76ers, às 22h de Brasília, no NBA League Pass.

Manda para o amigo que viu o Iverson jogar.

Quem decide hoje: A) Maxey, B) Embiid ou C) LeBron? Comenta a letra.

"""+H_IG
T['tt_reel']="""76ers x Bucks já valeu final: em 2001, Iverson fez 44 pontos no jogo 7 da final do Leste. Hoje tem Bucks x 76ers, 22h de Brasília. Quem decide: A) Maxey B) Embiid C) LeBron? Comenta a letra. """+H_TT
T['x_aquecimento']="""Falta 1 hora: Bucks x 76ers, 22h de Brasília. ⏰

O 76ers (22-12) fecha a viagem contra o último do Leste, que perdeu 12 seguidos. LeBron e Embiid voltam; Edgecombe e Caldwell-Pope são dúvida (Inquirer).

Palpite da Nação (opinião): 76ers 124 x 108. Ao vivo aqui."""
if __name__=="__main__":
    import re
    for k,v in T.items():
        n=len(v)+len(re.findall(r'[\U0001F300-\U0001FAFF\u2600-\u27BF]',v))
        print(k,n,'X>280!' if k.startswith('x_') and n>280 else '', '—' in v or '–' in v)
