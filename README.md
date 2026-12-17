# Controle de Auxílio

Aplicação de linha de comando em Python para acompanhar um saldo de auxílio até a próxima data de pagamento. O programa registra o saldo e as datas em um arquivo JSON local, para que as informações sejam mantidas entre execuções.

## Funcionalidades

- Registra o saldo restante e a data do próximo pagamento.
- Atualiza automaticamente a data atual ao abrir o programa.
- Permite informar o valor gasto no dia e desconta esse valor do saldo.
- Solicita um novo pagamento quando a data registrada é alcançada.
- Calcula quantos dias faltam para o pagamento e mostra uma referência de gasto diário.
- Mantém os dados no arquivo `data.json`.

## Tecnologias

- Python 3
- Bibliotecas padrão: `json`, `datetime`, `calendar` e `os`
- Interface de linha de comando (CLI)

Nenhuma dependência externa é necessária.

## Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/murilobarroso627-blip/calculo_auxilio.git
   cd calculo_auxilio
   ```

2. Crie o arquivo `data.json` na pasta do projeto. Use datas no formato `AAAA-MM-DD`:

   ```json
   {
       "dia de hoje": "2026-12-16",
       "proximo pagamento": "2026-12-20",
       "saldo restante": 100
   }
   ```

   Ajuste os valores para a sua situação. A data do próximo pagamento deve ser posterior à data atual.

3. Execute:

   ```bash
   python menu.py
   ```

   Em alguns sistemas, use `python3 menu.py`.

## Como o programa funciona

A cada execução, o programa atualiza o campo `dia de hoje` para a data do computador. Se ainda houver saldo, pede o gasto do dia, confirma a informação e atualiza o saldo no arquivo JSON. Quando a data de pagamento chega, pede a próxima data e o valor recebido.

> O programa registra apenas o saldo atual; ele ainda não mantém uma lista de cada gasto realizado.

## Estrutura do repositório

```text
menu.py    # regras do programa e interface no terminal
data.json  # dados locais criados pelo usuário (não versionado neste repositório)
```

## Limitações conhecidas

- A primeira versão exige a criação manual de `data.json`.
- Os valores e datas informados pelo usuário ainda não têm validação completa.
- O cálculo de gasto diário pressupõe que a próxima data de pagamento seja futura.
- Não há histórico de transações, categorias de gastos ou interface gráfica.

## Próximos passos sugeridos

- Criar automaticamente um arquivo de dados inicial.
- Validar datas e valores de entrada.
- Registrar cada transação com data, descrição e valor.
- Exibir relatórios e um histórico de gastos.
- Evoluir o armazenamento de JSON para SQLite.
