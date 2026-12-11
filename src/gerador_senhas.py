import secrets
import string

config = {
    "tamanho": 10,
    "maiusculas": True,
    "minusculas": True,
    "numeros": True,
    "simbolos": False,
}


def formatar_status(valor):
    return "SIM" if valor else "NÃO"


def caracteres_ativos(cfg):
    caracteres = ""
    if cfg.get("maiusculas"):
        caracteres += string.ascii_uppercase
    if cfg.get("minusculas"):
        caracteres += string.ascii_lowercase
    if cfg.get("numeros"):
        caracteres += string.digits
    if cfg.get("simbolos"):
        caracteres += string.punctuation
    return caracteres if caracteres else None


def gerar_senha(cfg=config):
    caracteres = caracteres_ativos(cfg)
    if not caracteres:
        print(
            "\nErro: ao menos uma opção (maiúsculas, minúsculas, números ou símbolos) "
            "precisa estar ativada para gerar uma senha.\n"
        )
        return None

    tamanho = cfg.get("tamanho", 10)
    return "".join(secrets.choice(caracteres) for _ in range(tamanho))


def ativar_desativar_opcao(cfg, chave):
    if chave not in cfg:
        print(f"\nA opção '{chave}' não existe na configuração.\n")
        return

    valor_atual = cfg[chave]
    print(f"\nOpção '{chave}' está atualmente: {'ATIVADA' if valor_atual else 'DESATIVADA'}")
    print("1 - Ativar")
    print("2 - Desativar")
    escolha = input("O que você deseja fazer? (1/2): ").strip()

    if escolha == "1":
        if valor_atual:
            print(f"A opção '{chave}' já está ativada.\n")
        else:
            cfg[chave] = True
            print(f"Opção '{chave}' ativada com sucesso.\n")
    elif escolha == "2":
        if not valor_atual:
            print(f"A opção '{chave}' já está desativada.\n")
        else:
            cfg[chave] = False
            print(f"Opção '{chave}' desativada com sucesso.\n")
    else:
        print("Escolha inválida. Nenhuma alteração foi feita.\n")


def tamanho_senha(cfg):
    while True:
        try:
            entrada = input("Digite o tamanho desejado para a senha (1 a 128): ").strip()
            tamanho = int(entrada)
            if tamanho < 1 or tamanho > 128:
                print("O tamanho da senha deve estar entre 1 e 128 caracteres. Tente novamente.\n")
                continue
            cfg["tamanho"] = tamanho
            print(f"Tamanho da senha definido para {tamanho} caracteres.\n")
            break
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro válido.\n")


def validar_forca_senha(senha):
    if not senha:
        return "Inválida", ["Nenhuma senha foi digitada."]

    faltando = []
    pontos = 0

    if len(senha) >= 8:
        pontos += 1
    else:
        faltando.append("ter pelo menos 8 caracteres")

    if len(senha) >= 12:
        pontos += 1

    if any(c.islower() for c in senha):
        pontos += 1
    else:
        faltando.append("letras minúsculas")

    if any(c.isupper() for c in senha):
        pontos += 1
    else:
        faltando.append("letras maiúsculas")

    if any(c.isdigit() for c in senha):
        pontos += 1
    else:
        faltando.append("números")

    if any(c in string.punctuation for c in senha):
        pontos += 1
    else:
        faltando.append("símbolos especiais")

    if pontos <= 2:
        nivel = "Fraca"
    elif pontos <= 4:
        nivel = "Média"
    else:
        nivel = "Forte"

    return nivel, faltando


def exibir_menu(cfg):
    print("\n======================================== GERADOR DE SENHAS =========================================")
    print(
        f"Configuração atual: {cfg['tamanho']} caracteres | "
        f"Maiúsculas: {formatar_status(cfg['maiusculas'])} | "
        f"Minúsculas: {formatar_status(cfg['minusculas'])} | "
        f"Números: {formatar_status(cfg['numeros'])} | "
        f"Símbolos: {formatar_status(cfg['simbolos'])}\n"
    )
    print("1. Gerar nova senha")
    print("2. Definir tamanho da senha")
    print("3. Ativar/Desativar letras maiúsculas")
    print("4. Ativar/Desativar letras minúsculas")
    print("5. Ativar/Desativar números")
    print("6. Ativar/Desativar símbolos especiais")
    print("7. Validar força de uma senha")
    print("8. Sair")


def main():
    opcoes_chave = {
        "3": "maiusculas",
        "4": "minusculas",
        "5": "numeros",
        "6": "simbolos",
    }

    while True:
        exibir_menu(config)
        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "1":
            senha_gerada = gerar_senha(config)
            if senha_gerada:
                print(f"\nSenha gerada: {senha_gerada}\n")
        elif escolha == "2":
            tamanho_senha(config)
        elif escolha in opcoes_chave:
            ativar_desativar_opcao(config, opcoes_chave[escolha])
        elif escolha == "7":
            senha_para_validar = input("\nDigite a senha para validar: ")
            nivel, faltando = validar_forca_senha(senha_para_validar)
            if nivel == "Inválida":
                print(f"\nSenha inválida: {'; '.join(faltando)}\n")
            elif faltando:
                print(f"\nForça da senha: {nivel}. Sugestões: {'; '.join(faltando)}\n")
            else:
                print(f"\nForça da senha: {nivel}. Nenhum critério pendente!\n")
        elif escolha == "8":
            print("\nEncerrando o Gerador de Senhas. Até mais!\n")
            break
        else:
            print("\nOpção inválida. Escolha um número de 1 a 8.\n")


if __name__ == "__main__":
    main()


