from reportlab.lib.enums import TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
import gui

# --- Texto que você quer transformar em PDF ---
# Você pode substituir por uma string gerada automaticamente, lida de arquivo ou até de OCR.

# Chama a função para pegar todos os dados
dados = gui.iniciar()

# Pega a quantidade de discursantes
quantidade_discursantes = len(dados)

# Loop para criar todos os PDFs
for c in range(quantidade_discursantes):
    texto = f"""
    <font size="13"><b>RAMO BARREIRAS 1</b></font>
    Distrito Barreiras – Missão Brasília.
    
    
    
    Prezado(a) Irmã(o): <b>{dados[c][0]}</b>, a Presidência do Ramo Barreiras 1 tem o prazer de convidá-lo(a) para participar da Reunião Sacramental do Ramo, no dia <b>{dados[c][1]}</b> como o(a) <b>{dados[c][2]}º orador(a)</b>.
    <b>O seu tema é: {dados[c][3]}</b>
    <b>Durante o período: {dados[c][4]} Minutos</b>
    
    <b>Veja algumas ideias sobre como preparar, organizar e dar seu discurso.</b>
    Um dos propósitos da reunião sacramental é “ensinar o evangelho” e “fortalecer a fé e o testemunho” (Administração da Igreja, 2010, p. 147). O Senhor confiou a você parte dessa responsabilidade. Você terá a oportunidade de ensinar e inspirar os membros de sua ala. Veja algumas ideias sobre como preparar, organizar e dar seu discurso.
    
    <b>1. Preparar e Ensinar pelo Espírito</b>
    Doutrina e Convênios 42:14 nos ensina como obter a influência do Espírito ao ensinar: “E o Espírito ser-vos-á dado pela oração da fé”. Inicie a preparação de seu discurso com uma oração sincera. O Espírito Santo “mostrará todas as coisas que [você deve] fazer” ao preparar e dar seu discurso (2 Néfi 32:5). Peça a Deus que ilumine sua mente para que você saiba o que deve falar e qual a melhor maneira de passar as informações.
    
    <b>2. Organizar</b>
    Ao selecionar em espírito de oração o que você vai falar em seu discurso, leve em consideração estes elementos principais que podem estar organizados em qualquer ordem. Fale de uma doutrina ou um princípio relacionado ao seu tema. Utilize as escrituras para ensinar a respeito da doutrina (ver D&C 42:12; 52:9) e explique como essa doutrina é importante para a congregação. Conte experiências que edifiquem a fé das pessoas — fale especialmente de suas experiências pessoais. Preste seu testemunho do tema e de tudo o mais que se sentir inspirado a testificar.
    
    <b>3. Fale de Coração</b>
    É sempre melhor preparar um esboço simples do que você irá falar em vez de escrever e ler todo o discurso palavra por palavra. Ler um discurso pode fazer com que você se restrinja a falar exatamente o que está escrito em vez de fazer adaptações conforme o Espírito Santo o inspirar naquele momento (ver D&C 100:6). 
    <b>Dicas para a Preparação</b>
    Comece a pensar no tema assim que for designado a dar o discurso. 
    Ore para obter a orientação do Espírito enquanto você decide o que vai falar. Reflita sobre suas próprias experiências relacionadas ao tema e como você vai compartilhá-las.
    Leia a respeito do tema nas escrituras. Marque ou escreva as coisas que você se sentir inspirado a usar.
    <b>Dicas para a Apresentação</b>
    Observe o tempo que lhe foi reservado. É preferível que o discurso seja encerrado um ou dois minutos antes, mas jamais ultrapasse o que lhe foi designado. Isso é descortês com o próximo orador ou o que estiver programado.
    Leve as escrituras que serão lidas com as páginas marcadas para ganhar tempo.
    Se o discurso ou parte dele estiver escrito, leia-o antes para certificar se o mesmo está dentro do tempo que lhe foi reservado.
    Use o discurso para estimular as pessoas a viverem o evangelho de forma digna, mas jamais para “queimar alguém”.
    Chegue com 10 minutos de antecedência ao início da reunião, dirija-se ao banco onde estão sentados os líderes eclesiásticos; se estiver com crianças pequenas não as leve com você para o púlpito, certifique-se de pedir ajuda antes do início da reunião para evitar possíveis interrupções e não saia do púlpito enquanto a reunião não for encerrada.
    Jamais inicie seu discurso pedindo silêncio à congregação. Não cumprimente, nem faça perguntas à congregação. Ex.: “Bom dia." Ou “vocês amam a Jesus?" Se todos responderem a sua pergunta, a reverência será quebrada.
    Não inicie dizendo a todos o quanto você se sente inadequado ou que não queria dar o discurso.
    Fale devagar, com clareza e num tom de voz alto o suficiente para todos ouvirem.
    Não movimente as mãos excessivamente. Moças, se vocês costumam mexer nos cabelos ou nos acessórios, é melhor deixar seu cabelo para trás e suas bijuterias em casa.
    Não leia seu discurso com a cabeça baixa. Olhe para frente o máximo possível e tente olhar nos olhos das pessoas da
    congregação. Se ficar nervoso, dê uma pausa e respire fundo. Depois siga com seu discurso.
    <b>Recursos Úteis</b>
    Guia para Estudo das Escrituras: No final da combinação tríplice das escrituras e pela Internet você encontra definições e escrituras pesquisando o tema do discurso.
    Conferência Geral: Os discursos dos líderes da Igreja na conferência geral são excelentes recursos para estudar seu tema. Os relatórios das conferências são publicados nas edições de maio e novembro da revista A Liahona ou na Internet no site conference.LDS.org.
    Livreto Sempre Fiéis: Tópicos do Evangelho, Para o Vigor da Juventude, LDS.org: No site oficial da Igreja, LDS.org, você pode pesquisar artigos, discursos e outros materiais sobre seu tema. Basta digitar o tema na barra de pesquisa que fica no canto superior direito da página. Youth.LDS.org: No site youth.LDS.org, desenvolvido especialmente para os jovens, você pode encontrar citações e discursos de líderes da Igreja e também pesquisar artigos sobre seu tema.
    Leve este convite ao púlpito e leia novamente 10 minutos antes de começar o seu discurso.
    """

    # --- Criar PDF ---

    # Aqui você define onde o PDF será salvo
    output_path = f"discurso_{dados[c][0]}.pdf"

    # Define documento (A4 como tamanho de página)
    doc = SimpleDocTemplate(output_path, pagesize=A4)

    # Pega estilos prontos do reportlab (tamanho de letra, espaçamento etc.)
    styles = getSampleStyleSheet()

    # Estilo com mais espaçamento
    my_style = ParagraphStyle(
        'MyStyle',
        parent=styles['Normal'],
        fontSize=10,
        leading=13,
        alignment= TA_JUSTIFY
    )

    # Lista de elementos (parágrafos, espaçadores, tabelas etc.)
    story = []

    # Adiciona cada linha do texto ao PDF
    for linha in texto.split("\n"):
        story.append(Paragraph(linha.strip(), my_style))  # adiciona o parágrafo
        story.append(Spacer(10, 5))  # adiciona um espaço de 12 pontos (pula uma linha)

    # Monta o PDF final
    doc.build(story)

