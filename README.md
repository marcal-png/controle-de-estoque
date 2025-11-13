# 📦 Sistema de Controle de Estoque (Logística 4 Ruas)

## ✨ Visão Geral

Este projeto é um sistema de gerenciamento de estoque com interface de menu interativo desenvolvido em **Python**. Ele implementa uma lógica de **logística interna baseada em "Ruas"** para rastrear o status e a localização física dos produtos, garantindo um controle mais rigoroso sobre o inventário, desde o recebimento até a baixa final.

O sistema é robusto pois utiliza **JSON** para a **persistência de dados**, assegurando que todas as informações de estoque sejam salvas e carregadas automaticamente a cada execução.

---

## 🛣️ Lógica de Logística por "Ruas"

O projeto utiliza quatro status principais (representados como "Ruas" virtuais) para gerenciar o ciclo de vida do produto:

| Rua | Status | Propósito |
| :--- | :--- | :--- |
| **Rua A** | Recebimento | Ponto de entrada de todos os novos produtos. O item fica aguardando movimentação. |
| **Rua D** | Disponível para Venda | O item está em boas condições e liberado para ser vendido. |
| **Rua Q** | Avariado (Quarentena) | Produtos danificados ou defeituosos que aguardam descarte ou baixa definitiva. |
| **Rua R** | Furo / Perda | Produtos que foram registrados como perda de estoque (furto, extravio). |

---

## 🛠️ Funcionalidades Implementadas

O sistema oferece um menu de console intuitivo com as seguintes operações:

* **Adicionar Produto (Rua A):** Registra a entrada de novas unidades no estoque.
* **Movimentar Produto:** Altera o status (`Rua`) de um produto (ex: de `A` para `D` ou `Q`).
* **Registrar Venda:** Subtrai unidades, verificando se o produto está na `Rua D` (disponível).
* **Consultar Estoque:** Exibe a quantidade atual e a `Rua` do produto.
* **Dar Baixa Definitiva:** Remove permanentemente unidades de produtos que estão nas ruas de perda (`Q` ou `R`).
* **Persistência de Dados:** Uso da biblioteca `json` para salvar o estado do estoque ao sair e carregá-lo ao iniciar.

---

## ⚙️ Tecnologias e Dependências

* **Linguagem:** Python 3.x
* **Módulos Padrão:** `json` (para persistência de dados) e `os` (para verificar arquivos).
* **Estrutura de Dados:** Dicionários (`dict`) aninhados para o banco de dados em memória.

---

## 🚀 Como Rodar o Projeto

Siga os passos abaixo para clonar o repositório e executar o sistema localmente.

1.  **Clone o Repositório:**
    ```bash
    git clone [https://github.com/marcal-png/controle-de-estoque.git](https://github.com/marcal-png/controle-de-estoque.git)
    cd controle-de-estoque
    ```

2.  **Execute o Programa:**
    ```bash
    python3 controle_estoque.py
    ```

3.  **Interaja:** O menu interativo será exibido, permitindo que você comece a registrar produtos e a testar as funcionalidades de logística.

---

## 👤 Autor

https://github.com/marcal-png/controle-de-estoque