import streamlit as st
import re
import random

# Configuração da página
st.set_page_config(page_title="Rastreio Nacional", page_icon="📦")

st.title("📦 Verificador de Pedidos Nacionais")
st.write("Valide o formato do código de rastreio e verifique o status do pedido.")

st.divider()

# 1. Entrada do Usuário
codigo = st.text_input("Digite o Código de Rastreio:", placeholder="Ex: BR123456789BR").strip().upper()

# 2. Lógica de Validação (Regex)
# O padrão procura: 2 letras + 9 números + 2 letras
padrao_correios = r"^[A-Z]{2}\d{9}[A-Z]{2}$"

if st.button("Verificar Pedido", type="primary"):
    if not codigo:
        st.warning("Por favor, digite um código.")
    
    # Valida se o código segue a regra dos Correios
    elif re.match(padrao_correios, codigo):
        st.success(f"✅ Código {codigo} validado com sucesso!")
        
        st.divider()
        st.subheader("Situação Atual do Pedido")
        
        # Simulação de status (em um sistema real, isso viria de uma API)
        status_possiveis = [
            {"status": "Objeto postado", "cor": "info", "detalhe": "O remetente entregou o objeto na agência."},
            {"status": "Em trânsito", "cor": "warning", "detalhe": "Objeto encaminhado para a unidade de distribuição da sua cidade."},
            {"status": "Saiu para entrega", "cor": "success", "detalhe": "O carteiro já está na rua para efetuar a entrega."},
            {"status": "Objeto entregue", "cor": "success", "detalhe": "Entrega efetuada com sucesso ao destinatário."}
        ]
        
        # Sorteia um status apenas para ilustrar o funcionamento da interface
        situacao = random.choice(status_possiveis)
        
        if situacao["cor"] == "success":
            st.success(f"**{situacao['status']}**")
        elif situacao["cor"] == "warning":
            st.warning(f"**{situacao['status']}**")
        else:
            st.info(f"**{situacao['status']}**")
            
        st.caption(situacao["detalhe"])
        
    else:
        st.error("❌ Código Inválido!")
        st.info("💡 **Dica:** O padrão nacional deve conter 2 letras no início, 9 números no meio e 2 letras no final (Total de 13 caracteres).")
        import streamlit as st
import re

# Configuração visual da página
st.set_page_config(page_title="Rastreio Nacional Pro", page_icon="📦")
st.title("📦 Sistema de Verificação de Pedidos")

st.divider()

# -----------------------------------------------------------------
# 1. NOSSO SIMULADOR DE BANCO DE DADOS (Dicionário Python)
# Aqui ficam os pedidos reais que já existem na nossa loja.
# -----------------------------------------------------------------
BANCO_DE_DADOS = {
    "BR123456789BR": {
        "cliente": "Carlos Silva",
        "produto": "Smartphone Galaxy S24",
        "status": "Saiu para entrega",
        "cor": "success",
        "detalhe": "O carteiro já está na sua rua!"
    },
    "AA987654321BR": {
        "cliente": "Mariana Costa",
        "produto": "Notebook Dell Inspiron",
        "status": "Em trânsito",
        "cor": "warning",
        "detalhe": "Objeto encaminhado para a unidade de distribuição."
    },
    "XP112233445BR": {
        "cliente": "Ana Souza",
        "produto": "Fone de Ouvido Bluetooth",
        "status": "Objeto entregue",
        "cor": "success",
        "detalhe": "Entregue no dia 15/06/2026."
    }
}

# -----------------------------------------------------------------
# 2. INTERFACE E ENTRADA DO USUÁRIO
# -----------------------------------------------------------------
st.write("Digite o código de rastreio para consultar o status no banco de dados.")

# Dica para quem estiver testando o app saber o que digitar
st.info("💡 **Códigos para teste:** `BR123456789BR`, `AA987654321BR` ou `XP112233445BR`")

codigo = st.text_input("Código de Rastreio:", placeholder="Ex: BR123456789BR").strip().upper()

# Padrão Regex: 2 letras, 9 números, 2 letras
padrao_correios = r"^[A-Z]{2}\d{9}[A-Z]{2}$"

# -----------------------------------------------------------------
# 3. LÓGICA DE BUSCA
# -----------------------------------------------------------------
if st.button("Consultar Pedido", type="primary"):
    if not codigo:
        st.warning("Por favor, digite um código.")
        
    # PASSO 1: Validar o formato do texto
    elif not re.match(padrao_correios, codigo):
        st.error("❌ Formato Inválido! O código deve seguir o padrão: 2 letras + 9 números + 2 letras.")
        
    # PASSO 2: Procurar o código validado no banco de dados
    else:
        if codigo in BANCO_DE_DADOS:
            # Se achou, pega os dados do pedido correspondente
            pedido = BANCO_DE_DADOS[codigo]
            
            st.success("✅ Pedido Localizado!")
            
            # Mostra as informações organizadas em colunas
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"👤 **Cliente:** {pedido['cliente']}")
            with col2:
                st.write(f"🛍️ **Produto:** {pedido['produto']}")
            
            st.divider()
            
            # Mostra o status com a cor correta
            st.subheader("Status do Rastreamento:")
            if pedido["cor"] == "success":
                st.success(f"**{pedido['status']}**")
            else:
                st.warning(f"**{pedido['status']}**")
                
            st.caption(f"Detalhe: {pedido['detalhe']}")
        else:
            # Se o formato está certo, mas o código não existe na nossa lista
            st.error("❌ Pedido não encontrado no nosso sistema. Verifique o número ou tente novamente mais tarde.")
            import streamlit as st
import re

# Configuração visual da página
st.set_page_config(page_title="Rastreio Nacional Pro", page_icon="📦")
st.title("📦 Sistema de Verificação de Pedidos")

st.divider()

# 1. NOSSO SIMULADOR DE BANCO DE DADOS
BANCO_DE_DADOS = {
    "BR123456789BR": {
        "cliente": "Carlos Silva",
        "produto": "Smartphone Galaxy S24",
        "status": "Saiu para entrega",
        "progresso": 75,
        "cor": "warning",
        "detalhe": "O carteiro já está na sua rua!"
    },
    "AA987654321BR": {
        "cliente": "Mariana Costa",
        "produto": "Notebook Dell Inspiron",
        "status": "Em trânsito",
        "progresso": 50,
        "cor": "warning",
        "detalhe": "Objeto encaminhado para a unidade de distribuição."
    },
    "XP112233445BR": {
        "cliente": "Ana Souza",
        "produto": "Fone de Ouvido Bluetooth",
        "status": "Objeto entregue",
        "progresso": 100,
        "cor": "success",
        "detalhe": "Entregue com sucesso."
    }
}

st.write("Digite o código de rastreio para consultar o status no banco de dados.")
st.info("💡 **Códigos para teste:** `BR123456789BR`, `AA987654321BR` ou `XP112233445BR`")

codigo = st.text_input("Código de Rastreio:", placeholder="Ex: BR123456789BR").strip().upper()

padrao_correios = r"^[A-Z]{2}\d{9}[A-Z]{2}$"

if st.button("Consultar Pedido", type="primary"):
    if not codigo:
        st.warning("Por favor, digite um código.")
        
    elif not re.match(padrao_correios, codigo):
        st.error("❌ Formato Inválido! O código deve seguir o padrão: 2 letras + 9 números + 2 letras.")
        
    else:
        if codigo in BANCO_DE_DADOS:
            pedido = BANCO_DE_DADOS[codigo]
            st.success("✅ Pedido Localizado!")
            
            # Informações do Cliente
            col1, col2 = st.columns(2)
            with col1:
                st.write(f"👤 **Cliente:** {pedido['cliente']}")
            with col2:
                st.write(f"🛍️ **Produto:** {pedido['produto']}")
            
            st.divider()
            
            # Status e Barra de Progresso
            st.subheader("Evolução do Envio:")
            
            # Mostra o texto do status atual
            st.markdown(f"**Status Atual:** `{pedido['status']}`")
            
            # Mostra a barra preenchendo dinamicamente (de 0.0 a 1.0)
            porcentagem = pedido["progresso"] / 100
            st.progress(porcentagem)
            
            st.caption(f"💡 {pedido['detalhe']}")
            
            # Se chegou em 100%, joga um confete na tela para comemorar!
            if pedido["progresso"] == 100:
                st.balloons()
        else:
            st.error("❌ Pedido não encontrado no sistema.")