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
#📋 Checklist para a Entrega (Não esqueça de nada!)
#Para garantir que você cumpra todos os critérios de avaliação:


#O que enviar no Google Sala de Aula:

#O link do seu código (se usou o Google Colab ou Repl.it, clique em "Compartilhar" ou "Share" e pegue o link público).
