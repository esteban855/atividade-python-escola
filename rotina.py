
Conversa com o Gemini
Como fazer?

● Atividade individual ou em duplas;

● Compartilhar links, códigos ou prints na tarefa do Google Sala de Aula;

● Enviar os scripts criados no ambiente virtual e os registros da atividade lúdica

realizada em sala.

O que fazer?

Primeiros passos e prática com Python na Sala de Informática

● Recursos: Computadores com acesso (controlado) à internet, de forma

individual ou em duplas.

● Tempo estimado: 1 período (50 minutos).

● Ideia base: Apresentar a linguagem Python utilizando elementos gratuitos e de

fácil acesso na internet, trazendo a sua essência e exemplos práticos para o

dia a dia dos alunos.

● Acessar o ambiente de desenvolvimento Python online indicado pelo professor

(GitHub, Google Colab ou Repl.it) utilizando as credenciais da escola.

● Assistir ao vídeo indicado para conhecer as principais funções e a essência da

linguagem (veja esta mídia ao final deste arquivo, em materiais de apoio).

● Responder (em formato de comentários textuais dentro do próprio código):

○ Como a programação e o Python podem fazer parte da minha rotina de

estudante?

○ Quais tarefas diárias costumam ser repetitivas e poderiam ser automatizadas

com código?

○ O que ajuda a tornar o Python uma linguagem tão acessível para iniciantes?

● Após a reflexão, crie um conjunto de scripts (códigos) no ambiente virtual com

o tema:

● "Python no meu dia a dia: automatizando a rotina"

● Cada trecho de código deve representar um aspecto ou conceito essencial da

programação:

○ Entrada e Saída: Interação com o usuário através de saídas de texto e coletas

de dados (print e input).



○ Operações Matemáticas: Uma mini calculadora prática para somar médias

escolares ou organizar finanças diárias.

○ Decisões Automatizadas: Uso de estruturas condicionais (if/else) aplicadas a

situações reais (ex: verificar se a nota é suficiente para a aprovação).

○ Repetições no Cotidiano: Simulação de processos repetitivos do dia a dia

através de loops condicionais (for ou while).

● Utilizar no mínimo 3 recursos do Python, por exemplo:

○ variáveis

○ comandos print e input

○ estruturas condicionais (if/else)

○ operadores aritméticos

○ comentários explicativos com #

Critérios de avaliação

● Organização das ideias e estruturação da lógica nos códigos em Python

● Criatividade e aplicação prática dos exemplos na vida real de adolescentes

● Uso correto das ferramentas digitais e da sintaxe básica apresentada

● Entrega das evidências (links, códigos ou fotos dos registros) dentro do prazo

Materiais de apoio

● Tutorial Prático de Python para Iniciantes (Ambiente Online)

● https:Python_Iniciantes (Ex.:)

● A Essência da Programação e Exemplos para o Cotidiano

● Essencia_Programação

● Integração: Lógica de Programação Desplugada e Atividades Lúdicas

● Lógica_sem PC 

Com certeza! Vamos estruturar essa atividade de um jeito bem prático para você garantir uma nota excelente. Abaixo, preparei o esqueleto do arquivo em Python que você vai criar no ambiente virtual (Google Colab, Repl.it ou GitHub), já com as respostas reflexivas em formato de comentários e os quatro scripts solicitados.

Você pode copiar o código abaixo, testar no ambiente online e personalizar os textos com as suas próprias ideias!

💻 Código Pronto para a Atividade
Python
# ==============================================================================
# ATIVIDADE: Python no meu dia a dia: automatizando a rotina
# Aluno(s): [Seu Nome / Nome da Dupla]
# ==============================================================================

# ------------------------------------------------------------------------------
# RESPOSTAS DAS PERGUNTAS REFLEXIVAS (Comentários textuais)
# ------------------------------------------------------------------------------
# 1. Como a programação e o Python podem fazer parte da minha rotina de estudante?
# R: O Python pode ajudar a organizar meus horários de estudos, calcular minhas médias
#    automaticamente e até criar alarmes ou lembretes para os dias de provas.

# 2. Quais tarefas diárias costumam ser repetitivas e poderiam ser automatizadas?
# R: Calcular a média final de várias matérias, conferir quantas faltas eu ainda posso
#    ter, e converter listas de tarefas em cronogramas.

# 3. O que ajuda a tornar o Python uma linguagem tão acessível para iniciantes?
# R: A sua sintaxe é muito limpa e parece com o inglês comum (como 'if', 'while', 'print').
#    Além disso, não precisamos de códigos gigantes para fazer coisas simples.


# ------------------------------------------------------------------------------
# PARTE 1: Entrada e Saída (Interação com o usuário)
# ------------------------------------------------------------------------------
print("--- Bem-vindo ao Assistente Escolar em Python! ---")
nome_estudante = input("Digite o seu nome: ")
print(# O comando print exibe mensagens na tela
    f"Olá, {nome_estudante}! Vamos organizar a sua rotina hoje?\n"
)


# ------------------------------------------------------------------------------
# PARTE 2: Operações Matemáticas (Calculadora de Médias)
# ------------------------------------------------------------------------------
print("--- Calculadora de Média Trimestral ---")
# Usamos float() para permitir notas com pontos (ex: 7.5)
nota1 = float(input("Digite a nota do 1º Trabalho: "))
nota2 = float(input("Digite a nota da Prova: "))

# Operação matemática para calcular a média aritmética
media_final = (nota1 + nota2) / 2
print(f"Sua média nesta matéria foi: {media_final}\n")


# ------------------------------------------------------------------------------
# PARTE 3: Decisões Automatizadas (Verificação de Aprovação)
# ------------------------------------------------------------------------------
print("--- Sistema de Status do Aluno ---")
nota_de_corte = 6.0

# Estrutura condicional (if/else) para tomar decisões baseadas na nota
if media_final >= nota_de_corte:
    print("🎉 Parabéns! Você foi aprovado nesta matéria.")
else:
    print("📚 Atenção: Você ficou de recuperação. Hora de revisar a matéria!")
print("\n")


# ------------------------------------------------------------------------------
# PARTE 4: Repetições no Cotidiano (Contador de dias de estudo)
# ------------------------------------------------------------------------------
print("--- Cronograma: Contagem Regressiva para as Férias ---")
# Simulação de um loop para contar os dias que faltam para o recesso escolar
dias_restantes = 5

while dias_restantes > 0:
    print(f"Faltam {dias_restantes} dias de aula... Continue estudando!")
    dias_restantes = dias_restantes - 1  # Diminui 1 dia a cada repetição

print("🏁 Chegou o final de semana ou as férias! Aproveite para descansar!")
📋 Checklist para a Entrega (Não esqueça de nada!)
Para garantir que você cumpra todos os critérios de avaliação:

Recursos Utilizados: O código acima já usa variáveis, print/input, if/else, operadores aritméticos e comentários com # (mais do que os 3 mínimos exigidos).

O que enviar no Google Sala de Aula:

O link do seu código (se usou o Google Colab ou Repl.it, clique em "Compartilhar" ou "Share" e pegue o link público).

O script: Você pode baixar o arquivo como .py ou colar o código direto na caixinha de texto da tarefa.

Foto da Atividade Lúdica: Tire uma foto do registro da atividade "desplugada" (sem computador) que o professor passou em sala e anexe junto.




Suas conversas com Instituto de Educação São Francisco não são usadas para aprimorar nossos modelos. O Gemini não é humano. Ele pode cometer erros. Por isso, é bom checar as respostas. Sua privacidade e o GeminiAbre em uma nova janela

