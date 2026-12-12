"""Planejador de Estudos: ajuda o estudante a decidir o que estudar primeiro."""

import json
from datetime import date, datetime

ARQUIVO = "tarefas.json"


def carregar_tarefas():
    """Lê as tarefas salvas. Se o arquivo não existir, começa com lista vazia."""
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print(f"Aviso: o arquivo {ARQUIVO} está corrompido. Uma cópia foi guardada.")
        with open(ARQUIVO, "rb") as original, open(ARQUIVO + ".bak", "wb") as copia:
            copia.write(original.read())
        return []


def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(tarefas, arquivo, ensure_ascii=False, indent=2)


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Este campo não pode ficar vazio.")


def ler_numero(mensagem, minimo, maximo):
    """Repete a pergunta até receber um número dentro do intervalo."""
    while True:
        try:
            numero = float(input(mensagem).replace(",", "."))
            if minimo <= numero <= maximo:
                return numero
        except ValueError:
            pass
        print(f"Digite um número entre {minimo} e {maximo}.")


def ler_data(mensagem):
    while True:
        texto = input(mensagem).strip()
        try:
            return datetime.strptime(texto, "%d/%m/%Y").date()
        except ValueError:
            print("Data inválida. Use o formato DD/MM/AAAA.")


def dias_restantes(tarefa):
    prazo = date.fromisoformat(tarefa["prazo"])
    return (prazo - date.today()).days


def calcular_prioridade(tarefa):
    """Prioridade = peso x horas necessárias por dia até o prazo."""
    dias = max(dias_restantes(tarefa) + 1, 1)  # o dia de hoje também conta
    return tarefa["peso"] * tarefa["horas"] / dias


def ordenar_pendentes(tarefas):
    """Atrasadas primeiro; depois, da maior para a menor prioridade."""
    pendentes = [t for t in tarefas if not t["concluida"]]
    return sorted(
        pendentes,
        key=lambda t: (dias_restantes(t) >= 0, -calcular_prioridade(t)),
    )


def situacao(tarefa):
    dias = dias_restantes(tarefa)
    if dias < 0:
        return "ATRASADA"
    if dias == 0:
        return "vence HOJE"
    if dias == 1:
        return "vence amanhã"
    return f"vence em {dias} dias"


def adicionar_tarefa(tarefas):
    tarefa = {
        "disciplina": ler_texto("Disciplina: "),
        "descricao": ler_texto("Atividade: "),
        "prazo": ler_data("Prazo (DD/MM/AAAA): ").isoformat(),
        "peso": int(ler_numero("Importância (1 a 5): ", 1, 5)),
        "horas": ler_numero("Horas de estudo necessárias: ", 0.5, 100),
        "concluida": False,
    }
    tarefas.append(tarefa)
    salvar_tarefas(tarefas)
    print("Tarefa cadastrada.")


def listar_tarefas(tarefas):
    pendentes = ordenar_pendentes(tarefas)
    if not pendentes:
        print("Nenhuma tarefa pendente.")
        return
    for numero, t in enumerate(pendentes, start=1):
        print(
            f"{numero}. [{t['disciplina']}] {t['descricao']} | {situacao(t)} | "
            f"faltam {t['horas']:g} h | importância {t['peso']}"
        )


def montar_plano(tarefas, horas_livres):
    """Distribui as horas de hoje, seguindo a ordem de prioridade."""
    plano = []
    for tarefa in ordenar_pendentes(tarefas):
        if horas_livres <= 0:
            break
        horas = min(tarefa["horas"], horas_livres)
        plano.append((tarefa, horas))
        horas_livres -= horas
    return plano


def mostrar_plano(tarefas):
    horas_livres = ler_numero("Quantas horas você tem hoje? ", 0.5, 16)
    plano = montar_plano(tarefas, horas_livres)
    if not plano:
        print("Nenhuma tarefa pendente.")
        return
    print("\nPlano de estudos de hoje:")
    for tarefa, horas in plano:
        print(f"- {horas:g} h: [{tarefa['disciplina']}] {tarefa['descricao']}")


def concluir_tarefa(tarefas):
    pendentes = ordenar_pendentes(tarefas)
    listar_tarefas(tarefas)
    if not pendentes:
        return
    numero = int(ler_numero("Número da tarefa concluída (0 cancela): ", 0, len(pendentes)))
    if numero == 0:
        return
    pendentes[numero - 1]["concluida"] = True
    salvar_tarefas(tarefas)
    print("Tarefa concluída.")


def main():
    tarefas = carregar_tarefas()
    acoes = {
        "1": adicionar_tarefa,
        "2": listar_tarefas,
        "3": mostrar_plano,
        "4": concluir_tarefa,
    }
    while True:
        print("\n=== PLANEJADOR DE ESTUDOS ===")
        print("1 - Cadastrar tarefa")
        print("2 - Ver tarefas por prioridade")
        print("3 - Gerar plano de hoje")
        print("4 - Concluir tarefa")
        print("0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            print("Bons estudos!")
            break
        if opcao in acoes:
            acoes[opcao](tarefas)
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
