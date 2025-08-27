import argparse

class Credential:
    """Representa uma única credencial (serviço, usuário, senha)."""
    def __init__(self, service, username, password):
        self.service = service
        self.username = username
        self.password = password

DB_FILE = "vault.csv"

def carregar_credenciais():
    """Lê o arquivo CSV e retorna uma lista de objetos Credential."""
    lista_de_credenciais = []
    try:
        with open(DB_FILE, 'r') as f:
            for linha in f:
                linha_limpa = linha.strip()
                if linha_limpa:
                    partes = linha_limpa.split(',')

                    if len(partes) == 3:
                        credential_obj = Credential(service=partes[0], username=partes[1], password=partes[2])
                        lista_de_credenciais.append(credential_obj)
    except FileNotFoundError:
        pass

    return lista_de_credenciais

def salvar_credenciais(lista_de_credenciais):
    """Pega uma lista de objetos Credential e a salva no arquivo CSV."""
    with open(DB_FILE, 'w') as f:
        for cred in lista_de_credenciais:
            linha = f"{cred.service},{cred.username},{cred.password}\n"
            f.write(linha)

def adicionar_credencial(args):
    """Usa os dados de args para criar um novo objeto Credential e salvá-lo."""
    lista_atual = carregar_credenciais()

    nova_credential = Credential(service=args.service, username=args.user, password=args.password)
    lista_atual.append(nova_credential)
    salvar_credenciais(lista_atual)

    print(f"[+] Credencial para o serviço '{args.service}' salva com sucesso!")

def listar_credenciais(args):
    """Exibe para o usuário todas as credenciais salvas no cofre."""
    lista_credenciais = carregar_credenciais()

    if lista_credenciais:
        print("\n--- CREDENCIAIS SALVAS ---")
        for i, cred in enumerate(lista_credenciais, 1):
            print(f"--------------------------")
            print(f"Entrada #{i}")
            print(f"  Serviço: {cred.service}")
            print(f"  Usuário: {cred.username}")
            print(f"  Senha:   {cred.password}") 
            print(f"--------------------------")
    else:
        print("[-] O cofre está vazio.")
        return

def main():
    """Função principal que configura o argparse e executa o programa."""
    parser = argparse.ArgumentParser(description="PyVault - Seu Cofre de Credenciais Local")
    subparsers = parser.add_subparsers(dest='command', required=True, help='Comandos disponíveis.')

    parser_add = subparsers.add_parser('add', help='Adicionar uma nova Credencial')
    parser_add.add_argument('--service', required=True, help='Nome do serviço(ex: gmail.com)')
    parser_add.add_argument('--user', required=True, help='Nome de usuário ou e-mail')
    parser_add.add_argument('--password', required=True, help='Senha para o serviço')
    parser_add.set_defaults(func=adicionar_credencial)

    parser_list = subparsers.add_parser('list', help="Listar todas as credenciais.")
    parser_list.set_defaults(func=listar_credenciais)

    args = parser.parse_args()
    args.func(args)

if __name__ == '__main__':
    main()