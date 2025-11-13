estoque = {}
import json
import os # Biblioteca para verificar se o arquivo existe

# ====================================================
# FUNÇÕES DE PERSISTÊNCIA DE DADOS (JSON)
# ====================================================

def carregar_estoque():
    """Carrega o dicionário de estoque do arquivo JSON, se existir."""
    nome_arquivo = 'estoque.json'
    if os.path.exists(nome_arquivo):
        try:
            with open(nome_arquivo, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("⚠️ Aviso: Arquivo estoque.json corrompido ou vazio. Iniciando com estoque vazio.")
            return {}
    return {} # Retorna um dicionário vazio se o arquivo não existir

def salvar_estoque():
    """Salva o estado atual do dicionário de estoque no arquivo JSON."""
    nome_arquivo = 'estoque.json'
    with open(nome_arquivo, 'w') as f:
        # Usa indent=4 para formatar o JSON de forma legível
        json.dump(estoque, f, indent=4)
    print(f"\n[💾 ESTOQUE SALVO] Dados persistidos em {nome_arquivo}.")


# ====================================================
# FUNÇÃO 1: ADICIONAR PRODUTO (Rua A) - COM VALIDAÇÃO
# ====================================================
def adicionar_produto(nome, quantidade):
    rua_destino = "Rua A"
    
    # --- VALIDAÇÃO PROFISSIONAL ---
    try:
        quantidade = int(quantidade)
        if quantidade <= 0:
            print("❌ Erro: A quantidade deve ser um número inteiro positivo.")
            return
    except ValueError:
        print("❌ Erro: A quantidade deve ser um número inteiro válido.")
        return
    # -----------------------------
    
    if nome in estoque:
        # SE JÁ EXISTE: Atualiza a quantidade e mantém a localização
        estoque[nome]['quantidade'] += quantidade
        print(f"✅ Recebimento registrado! Quantidade de '{nome}' atualizada. Novo total: {estoque[nome]['quantidade']} na {estoque[nome]['rua']}.")
    else:
        # SE É NOVO: Adiciona ao dicionário na Rua A
        estoque[nome] = {'quantidade': quantidade, 'rua': rua_destino}
        print(f"📦 Novo produto adicionado: '{nome}' na {rua_destino} com {quantidade} unidades.")


# ====================================================
# FUNÇÃO 2: MOVIMENTAR PRODUTO (Muda o status/rua)
# ====================================================
def movimentar_produto(nome, nova_rua):
    ruas_validas = ["Rua A", "Rua D", "Rua Q", "Rua R"]
    
    if nome not in estoque:
        print(f"❌ Erro: Produto '{nome}' não encontrado no estoque.")
        return
    
    if nova_rua not in ruas_validas:
        print(f"❌ Erro: Rua '{nova_rua}' é inválida. Use uma das seguintes: {', '.join(ruas_validas)}.")
        return

    produto = estoque[nome]
    rua_antiga = produto['rua']
    
    # Atualiza a "rua" (status) do produto
    produto['rua'] = nova_rua
    
    # Log de movimentação
    print(f"➡️ Movimentação Registrada: O produto '{nome}' (Total: {produto['quantidade']} unid.) foi movido da {rua_antiga} para a {nova_rua}.")
    
    # Mensagens específicas para as "ruas" especiais:
    if nova_rua == "Rua D":
        print("🎉 Agora disponível para venda! (Rua D)")
    elif nova_rua == "Rua Q":
        print("⚠️ Atenção: Item movido para Avariados. (Rua Q)")
    elif nova_rua == "Rua R":
        print("🚨 Alerta: Furo de Estoque/Perda registrado. (Rua R)")


# ====================================================
# FUNÇÃO 3: REGISTRAR VENDA (Saída de estoque da Rua D) - COM VALIDAÇÃO
# ====================================================
def registrar_venda(nome, quantidade_vendida):
    
    # --- VALIDAÇÃO PROFISSIONAL ---
    try:
        quantidade_vendida = int(quantidade_vendida)
        if quantidade_vendida <= 0:
            print("❌ Erro: A quantidade vendida deve ser um número inteiro positivo.")
            return
    except ValueError:
        print("❌ Erro: A quantidade vendida deve ser um número inteiro válido.")
        return
    # -----------------------------

    if nome not in estoque:
        print(f"❌ Erro: Produto '{nome}' não encontrado no estoque para venda.")
        return

    produto = estoque[nome]
    
    # 1. Verifica se está na Rua D (Disponível para Venda)
    if produto['rua'] != "Rua D":
        print(f"⚠️ Venda negada: '{nome}' não está na Rua D. Está na {produto['rua']}. Mova-o primeiro.")
        return

    # 2. Verifica se a quantidade é suficiente
    if produto['quantidade'] >= quantidade_vendida:
        produto['quantidade'] -= quantidade_vendida
        print(f"💰 Venda registrada! {quantidade_vendida} unidades de '{nome}' vendidas. Restam: {produto['quantidade']} na Rua D.")
        
        if produto['quantidade'] == 0:
            print(f"estoque zerado. É hora de fazer um novo pedido de '{nome}'.")
            
    else:
        # Se a quantidade for insuficiente
        print(f"🛑 ERRO DE ESTOQUE: Tentativa de vender {quantidade_vendida} de '{nome}', mas só há {produto['quantidade']}.")


# ====================================================
# FUNÇÃO 4: CONSULTAR ESTOQUE (Verifica status e quantidade)
# ====================================================
def consultar_estoque(nome):
    if nome in estoque:
        produto = estoque[nome]
        quantidade = produto['quantidade']
        rua = produto['rua']
        
        print(f"\n--- Consulta de Estoque para '{nome}' ---")
        print(f"📦 Quantidade Disponível: {quantidade} unidades")
        print(f"🗺️ Localização/Status: {rua}")
        
        # Mensagens de alerta baseadas na "Rua"
        if rua == "Rua A":
            print("❗ Pendente de Movimentação. Produto recém-chegado.")
        elif rua == "Rua Q":
            print("⚠️ Atenção: Este produto está avariado.")
        elif rua == "Rua R":
            print("🚨 Alerta: Este produto representa um furo/perda de estoque.")
    else:
        print(f"❌ Produto '{nome}' não encontrado no sistema.")


# ====================================================
# FUNÇÃO 5: DAR BAIXA DEFINITIVA (Remove de Rua Q ou R) - COM VALIDAÇÃO
# ====================================================
def dar_baixa(nome, quantidade_baixa):
    
    # --- VALIDAÇÃO PROFISSIONAL ---
    try:
        quantidade_baixa = int(quantidade_baixa)
        if quantidade_baixa <= 0:
            print("❌ Erro: A quantidade para baixa deve ser um número inteiro positivo.")
            return
    except ValueError:
        print("❌ Erro: A quantidade para baixa deve ser um número inteiro válido.")
        return
    # -----------------------------
    
    if nome not in estoque:
        print(f"❌ Erro: Produto '{nome}' não encontrado no estoque para dar baixa.")
        return

    produto = estoque[nome]
    
    # 1. Verifica se está em uma rua de perda/descarte
    if produto['rua'] not in ["Rua Q", "Rua R"]:
        print(f"⚠️ Baixa negada: '{nome}' está na {produto['rua']}. Mova-o para Rua Q ou R antes de dar baixa.")
        return

    # 2. Verifica se a quantidade é suficiente
    if produto['quantidade'] >= quantidade_baixa:
        produto['quantidade'] -= quantidade_baixa
        print(f"🗑️ Baixa definitiva registrada! {quantidade_baixa} unidades de '{nome}' removidas. Restam: {produto['quantidade']} na {produto['rua']}.")
        
        # Opcional: Se o estoque zerar após a baixa, removemos o produto do dicionário
        if produto['quantidade'] == 0:
            del estoque[nome]
            print(f"Produto '{nome}' removido completamente do sistema.")
            
    else:
        # Se a quantidade for insuficiente
        print(f"🛑 ERRO DE BAIXA: Tentativa de dar baixa em {quantidade_baixa} de '{nome}', mas só há {produto['quantidade']}.")


# ====================================================
# FUNÇÃO 6: EXIBIR MENU
# ====================================================
def exibir_menu():
    print("\n" + "="*40)
    print("  SISTEMA DE CONTROLE DE ESTOQUE (LOG)")
    print("="*40)
    print("1. Adicionar/Receber Produto (Rua A)")
    print("2. Movimentar Produto (A -> D/Q/R)")
    print("3. Registrar Venda (Saída de Rua D)")
    print("4. Consultar Estoque por Produto")
    print("5. Dar Baixa Definitiva (Rua Q/R)")
    print("0. Sair")
    print("-" * 40)


# ====================================================
# FUNÇÃO 7: MENU PRINCIPAL (LOOP)
# ====================================================
def menu_principal():
    global estoque # Permite modificar o dicionário global
    estoque = carregar_estoque() # CARREGA O ESTOQUE AO INICIAR

    while True:
        exibir_menu()
        
        try:
            opcao = input("Escolha uma opção: ")
            
            if opcao == '0':
                salvar_estoque() # SALVA O ESTOQUE ANTES DE SAIR
                print("👋 Sistema encerrado. Até mais!")
                break
            
            elif opcao == '1':
                nome = input("Nome do produto a adicionar: ")
                quantidade = input("Quantidade recebida: ")
                adicionar_produto(nome, quantidade)
                salvar_estoque() # SALVA APÓS ALTERAÇÃO
            
            elif opcao == '2':
                nome = input("Nome do produto a movimentar: ")
                nova_rua = input("Nova Rua (A, D, Q, R): ").upper()
                movimentar_produto(nome, "Rua " + nova_rua)
                salvar_estoque() # SALVA APÓS ALTERAÇÃO

            elif opcao == '3':
                nome = input("Nome do produto vendido: ")
                quantidade = input("Quantidade vendida: ")
                registrar_venda(nome, quantidade)
                salvar_estoque() # SALVA APÓS ALTERAÇÃO
                
            elif opcao == '4':
                nome = input("Nome do produto para consulta: ")
                consultar_estoque(nome)

            elif opcao == '5':
                nome = input("Nome do produto para baixa: ")
                quantidade = input("Quantidade a dar baixa: ")
                dar_baixa(nome, quantidade)
                salvar_estoque() # SALVA APÓS ALTERAÇÃO
                
            else:
                print("❌ Opção inválida. Tente novamente.")
                
        except Exception:
            # Captura exceções genéricas (ex: se a conversão de input falhar)
            print("❌ Ocorreu um erro inesperado. Tente novamente.")


# ====================================================
# INÍCIO DA EXECUÇÃO DO PROGRAMA
# ====================================================
if __name__ == "__main__":
    menu_principal()