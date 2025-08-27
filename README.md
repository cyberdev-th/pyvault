# PyVault - Cofre de Credenciais Local

`PyVault` é uma ferramenta de linha de comando (CLI) simples, desenvolvida em Python, para gerenciar um cofre local de credenciais (serviço, nome de usuário e senha).

Este projeto foi criado como um exercício prático para solidificar conceitos de Programação Orientada a Objetos (Classes), manipulação de arquivos CSV e a criação de interfaces de linha de comando com `argparse`.

**⚠️ Aviso de Segurança:** Este é um projeto de estudo e **não implementa criptografia**. As credenciais são salvas em texto plano. **NÃO USE ESTA FERRAMENTA PARA ARMAZENAR SENHAS REAIS.**

## Funcionalidades

* **Adicionar novas credenciais:** Salve entradas contendo serviço, nome de usuário e senha.
* **Listar todas as credenciais:** Visualize todas as entradas salvas no cofre de forma organizada.
* **Persistência de Dados:** As credenciais são salvas em um arquivo local `vault.csv`.
* **Estrutura Orientada a Objetos:** Cada credencial é gerenciada como um objeto da classe `Credential`, organizando melhor o código.

## Requisitos

* Python 3.10+

Nenhuma biblioteca externa é necessária.

## Instalação e Preparação

1.  **Clone o repositório:**
    ```bash
    git clone [https://github.com/devcyber-th/PyVault.git](https://github.com/devcyber-th/PyVault.git)
    ```

2.  **Navegue até a pasta do projeto:**
    ```bash
    cd PyVault
    ```

3.  **Crie e ative um ambiente virtual:**
    ```bash
    # Cria o ambiente
    python -m venv venv

    # Ativa o ambiente (Windows)
    .\venv\Scripts\activate

    # Ativa o ambiente (Linux/macOS)
    source venv/bin/activate
    ```

## Como Usar

### Adicionar uma Nova Credencial

Use o comando `add` com os parâmetros obrigatórios `--service`, `--user` e `--password`.

```bash
python pyvault.py add --service "github.com" --user "meu_usuario" --password "SenhaSuperSecreta123"
```

### Listar Credenciais Salvas

Use o comando `list` para ver todas as entradas no cofre.

```bash
python pyvault.py list
```

**Saída de Exemplo:**
```
--- CREDENCIAIS SALVAS ---
--------------------------
Entrada #1
  Serviço: github.com
  Usuário: meu_usuario
  Senha:   SenhaSuperSecreta123
--------------------------
```