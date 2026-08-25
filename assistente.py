import random
import secrets
import string
import json
import os
from datetime import datetime

ARQUIVO = "dados.json"

DISCIPLINAS = [
    "Estatística 2",
    "Contabilidade e Custos",
    "Gestão de Sistemas de Informação",
    "Finanças Empresariais",
    "Marketing",
    "Matemática Financeira"
]

MEMBROS = ["Emília", "Fernando", "Arleneid", "Humaira"]

FRASES = [
    "A disciplina de hoje constrói a liberdade de amanhã.",
    "Conhecimento sem prática é apenas potencial.",
    "Grandes resultados nascem de pequenas ações repetidas.",
    "A perseverança transforma dificuldade em experiência."
]

REFLEXOES = [
    "Nem todo atraso significa abandono.",
    "A fé não elimina a responsabilidade.",
    "Estudar também é desenvolver os talentos recebidos.",
    "Perseverar quando ninguém está vendo é disciplina."
]

def carregar_dados():
    if os.path.exists(ARQUIVO):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                return json.load(f)
        except:
            pass

    dados = {
        "notas": [],
        "lembretes": [],
        "historico": []
    }

    salvar_dados(dados)
    return dados

def salvar_dados(dados):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

dados = carregar_dados()

def titulo(texto):
    print("\n" + "=" * 44)
    print(texto.center(44))
    print("=" * 44)

def pausar():
    input("\nPressione ENTER para continuar...")
def menu():
    while True:
        titulo("🤖 CENTRAL DO ASSISTENTE")

        print("1. 📚 Estudos universitários")
        print("2. 📖 Assistente espiritual")
        print("3. ⏰ Lembretes")
        print("4. 👥 Organização do grupo")
        print("5. 🎲 Sorteio")
        print("6. 🧮 Matemática financeira")
        print("7. 📊 Probabilidades")
        print("8. 💬 Frases e reflexões")
        print("9. 🔐 Gerador de senha")
        print("10. 📝 Notas")
        print("0. 🚪 Sair")

        escolha = input("\nEscolha: ").strip()

        if escolha == "1":
            estudos()
        elif escolha == "2":
            espiritual()
        elif escolha == "3":
            lembretes()
        elif escolha == "4":
            grupo()
        elif escolha == "5":
            sorteio()
        elif escolha == "6":
            financeira()
        elif escolha == "7":
            probabilidades()
        elif escolha == "8":
            frases()
        elif escolha == "9":
            senha()
        elif escolha == "10":
            notas()
        elif escolha == "0":
            print("\nAté logo! 👋")
            break
        else:
            print("❌ Opção inválida.")
def estudos():
    titulo("📚 ESTUDOS UNIVERSITÁRIOS")

    for i, disciplina in enumerate(DISCIPLINAS, 1):
        print(f"{i}. {disciplina}")

    print("0. Voltar")

    escolha = input("\nDisciplina: ").strip()

    if escolha == "0":
        return

    try:
        disciplina = DISCIPLINAS[int(escolha) - 1]
    except:
        print("❌ Disciplina inválida.")
        pausar()
        return

    print(f"\n📚 Disciplina: {disciplina}")
    print("1. Registrar matéria estudada")
    print("2. Registrar dúvida")
    print("3. Ver registros")

    opcao = input("\nEscolha: ").strip()

    if opcao == "1":
        assunto = input("Assunto estudado: ")

        dados["historico"].append({
            "tipo": "estudo",
            "disciplina": disciplina,
            "assunto": assunto,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        })

        salvar_dados(dados)
        print("✅ Estudo registrado.")

    elif opcao == "2":
        duvida = input("Digite sua dúvida: ")

        dados["historico"].append({
            "tipo": "dúvida",
            "disciplina": disciplina,
            "texto": duvida,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        })

        salvar_dados(dados)
        print("✅ Dúvida registrada.")

    elif opcao == "3":
        encontrados = [
            x for x in dados["historico"]
            if x.get("disciplina") == disciplina
        ]

        if not encontrados:
            print("Nenhum registro.")
        else:
            for item in encontrados:
                print(item)

    pausar()
def espiritual():
    titulo("📖 ASSISTENTE ESPIRITUAL")

    print("1. Palavra de reflexão")
    print("2. Tema para estudo bíblico")
    print("3. Pergunta para meditação")
    print("0. Voltar")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        print("\n💭", random.choice(REFLEXOES))

    elif escolha == "2":
        temas = [
            "Fé e perseverança",
            "Amor ao próximo",
            "Sabedoria",
            "Perdão",
            "Humildade",
            "Oração",
            "Disciplina espiritual",
            "Esperança"
        ]
        print("\n📖 Tema:", random.choice(temas))

    elif escolha == "3":
        perguntas = [
            "Em que área da sua vida você precisa perseverar?",
            "O que você pode melhorar hoje?",
            "Que atitude sua poderia beneficiar outra pessoa?",
            "O que você aprendeu recentemente que mudou sua maneira de pensar?"
        ]
        print("\n🙏", random.choice(perguntas))

    pausar()
def lembretes():
    titulo("⏰ LEMBRETES")

    print("1. Criar lembrete")
    print("2. Ver lembretes")
    print("0. Voltar")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        texto = input("Descrição: ")
        horario = input("Horário (HH:MM): ")

        dados["lembretes"].append({
            "texto": texto,
            "horario": horario
        })

        salvar_dados(dados)
        print("✅ Lembrete salvo.")

    elif escolha == "2":
        if not dados["lembretes"]:
            print("Nenhum lembrete.")
        else:
            for i, item in enumerate(dados["lembretes"], 1):
                print(f"{i}. {item['horario']} - {item['texto']}")

    pausar()
def grupo():
    titulo("👥 ORGANIZAÇÃO DO GRUPO")

    print("Membros cadastrados:")

    for membro in MEMBROS:
        print("•", membro)

    print("\n1. Sortear responsável")
    print("2. Distribuir tarefas")
    print("0. Voltar")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        print("\n🎯 Responsável:", random.choice(MEMBROS))

    elif escolha == "2":
        tarefas = [
            "Leitura bíblica",
            "Oração",
            "Resumo",
            "Exortação"
        ]

        participantes = MEMBROS.copy()
        random.shuffle(participantes)

        print()

        for tarefa, pessoa in zip(tarefas, participantes):
            print(f"• {tarefa}: {pessoa}")

    pausar()
def sorteio():
    titulo("🎲 SORTEIO")

    print("1. Sortear membro")
    print("2. Sortear disciplina")
    print("3. Sortear número")
    print("0. Voltar")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        print("\n🎯", random.choice(MEMBROS))

    elif escolha == "2":
        print("\n📚", random.choice(DISCIPLINAS))

    elif escolha == "3":
        try:
            minimo = int(input("Mínimo: "))
            maximo = int(input("Máximo: "))

            if minimo > maximo:
                print("❌ O mínimo não pode ser maior que o máximo.")
            else:
                print("\n🎲 Resultado:", random.randint(minimo, maximo))

        except ValueError:
            print("❌ Digite números válidos.")

    pausar()
def financeira():
    titulo("🧮 MATEMÁTICA FINANCEIRA")

    print("1. Juros simples")
    print("2. Juros compostos")
    print("3. Montante")
    print("0. Voltar")

    escolha = input("\nEscolha: ").strip()

    try:
        if escolha == "1":
            capital = float(input("Capital: "))
            taxa = float(input("Taxa (%): ")) / 100
            tempo = float(input("Tempo: "))

            juros = capital * taxa * tempo
            montante = capital + juros

            print(f"\nJuros: {juros:.2f}")
            print(f"Montante: {montante:.2f}")

        elif escolha == "2":
            capital = float(input("Capital: "))
            taxa = float(input("Taxa (%): ")) / 100
            tempo = float(input("Tempo: "))

            montante = capital * (1 + taxa) ** tempo
            juros = montante - capital

            print(f"\nJuros: {juros:.2f}")
            print(f"Montante: {montante:.2f}")

        elif escolha == "3":
            capital = float(input("Capital: "))
            juros = float(input("Juros: "))

            print(f"\nMontante: {capital + juros:.2f}")

    except ValueError:
        print("❌ Digite valores numéricos válidos.")

    pausar()
def probabilidades():
    titulo("📊 PROBABILIDADES")

    print("Calculadora básica de probabilidade")
    print("P(A) = casos favoráveis / casos possíveis")

    try:
        favoraveis = int(input("\nCasos favoráveis: "))
        possiveis = int(input("Casos possíveis: "))

        if possiveis <= 0:
            print("❌ Casos possíveis deve ser maior que zero.")
        elif favoraveis < 0 or favoraveis > possiveis:
            print("❌ Os casos favoráveis devem estar entre 0 e os casos possíveis.")
        else:
            p = favoraveis / possiveis
            print(f"\nProbabilidade = {p:.4f}")
            print(f"Percentual = {p * 100:.2f}%")

    except ValueError:
        print("❌ Digite números inteiros válidos.")

    pausar()
def frases():
    titulo("💬 FRASES E REFLEXÕES")
    print("\n💡", random.choice(FRASES))
    print("\n💭", random.choice(REFLEXOES))
    pausar()


def senha():
    titulo("🔐 GERADOR DE SENHA")

    try:
        tamanho = int(input("Tamanho da senha: "))

        if tamanho < 4:
            print("❌ Use pelo menos 4 caracteres.")
        else:
            caracteres = string.ascii_letters + string.digits + "!@#$%&*"
            resultado = "".join(
                secrets.choice(caracteres)
                for _ in range(tamanho)
            )
            print("\n🔐 Senha:", resultado)

    except ValueError:
        print("❌ Digite um número válido.")

    pausar()


def notas():
    titulo("📝 NOTAS")

    print("1. Criar nota")
    print("2. Ver notas")
    print("0. Voltar")

    escolha = input("\nEscolha: ").strip()

    if escolha == "1":
        texto = input("Nota: ")

        dados["notas"].append({
            "texto": texto,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M")
        })

        salvar_dados(dados)
        print("✅ Nota salva.")

    elif escolha == "2":
        if not dados["notas"]:
            print("Nenhuma nota.")
        else:
            for i, nota in enumerate(dados["notas"], 1):
                print(f"\n{i}. {nota['texto']}")
                print(f"   {nota['data']}")

    pausar()


if __name__ == "__main__":
    menu()
