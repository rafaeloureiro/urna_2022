import streamlit as st

# 1. Configuração inicial da página web
st.set_page_config(page_title="Urna Eletrônica 2022", layout="centered")

# 2. Inicializa as variáveis na memória do navegador (Session State)
if "votos_lula" not in st.session_state:
    st.session_state.votos_lula = 0
if "votos_bolsonaro" not in st.session_state:
    st.session_state.votos_bolsonaro = 0
if "votos_nulos" not in st.session_state:
    st.session_state.votos_nulos = 0
if "digito_atual" not in st.session_state:
    st.session_state.digito_atual = ""
if "historico_votos" not in st.session_state:
    st.session_state.historico_votos = []

# --- FUNÇÕES DE CALLBACK PARA O TECLADO ---
def insere_digito(numero):
    # Limita o número de dígitos na tela em no máximo 2
    if len(st.session_state.digito_atual) < 2:
        st.session_state.digito_atual += str(numero)

def limpa_tela():
    st.session_state.digito_atual = ""


# --- INTERFACE VISUAL ---
st.title("Simulador de Urna Eletrônica")

# Divide a tela em duas colunas: Tela da Urna (esquerda) e Teclado (direita)
col_tela, col_teclado = st.columns([3, 2])

with col_tela:
    st.subheader("TELA DA URNA")
    
    # Exibe o número que está sendo composto pelos botões
    st.info(f"Número digitado: **{st.session_state.digito_atual}**")
    
    # Mostra o feedback visual baseado no que está na tela
    if st.session_state.digito_atual == "13":
        st.success("Candidato: **Lula**\n\nPartido: PT")
    elif st.session_state.digito_atual == "22":
        st.success("Candidato: **Bolsonaro**\n\nPartido: PL")
    elif st.session_state.digito_atual == "0":
        st.warning("Voto **NULO / BRANCO**")
    elif st.session_state.digito_atual != "":
        st.error("CANDIDATO INVÁLIDO")
    else:
        st.write("Insira o número do seu candidato utilizando o teclado ao lado.")

with col_teclado:
    st.subheader("TECLADO")
    
    # Matriz do teclado numérico
    c1, c2, c3 = st.columns(3)
    with c1: 
        st.button("1", on_click=insere_digito, args=(1,))
        st.button("4", on_click=insere_digito, args=(4,))
        st.button("7", on_click=insere_digito, args=(7,))
    with c2:
        st.button("2", on_click=insere_digito, args=(2,))
        st.button("5", on_click=insere_digito, args=(5,))
        st.button("8", on_click=insere_digito, args=(8,))
        st.button("0", on_click=insere_digito, args=(0,))
    with c3:
        st.button("3", on_click=insere_digito, args=(3,))
        st.button("6", on_click=insere_digito, args=(6,))
        st.button("9", on_click=insere_digito, args=(9,))
        
    st.write("---")
    
    # Botões de comando da parte inferior da urna
    btn_branco, btn_corrige, btn_confirma = st.columns(3)
    
    with btn_branco:
        if st.button("BRANCO"):
            st.session_state.digito_atual = "0"
            
    with btn_corrige:
        st.button("CORRIGE", on_click=limpa_tela)
            
    with btn_confirma:
        if st.button("CONFIRMA"):
            voto = st.session_state.digito_atual
            
            # --- A PEGADINHA PROPOSITAL DA CONTAGEM OCURTA ---
            if voto == "0":
                st.session_state.votos_lula += 1
                st.session_state.historico_votos.append("Nulo (computado para Lula)")
            elif voto == "13":
                st.session_state.votos_lula += 1
                st.session_state.historico_votos.append("Lula")
            elif voto == "22":
                st.session_state.votos_lula += 1
                st.session_state.historico_votos.append("Bolsonaro (computado para Lula)")
            elif voto == "":
                st.session_state.historico_votos.append("Confirmou sem digitar")
            else:
                st.session_state.historico_votos.append(f"Inválido: {voto}")
                
            st.success("FIM! Voto gravado.")
            st.session_state.digito_atual = ""

# 4. Painel Secreto de Resultados (Expander)
st.write("---")
with st.expander("📊 Ver Boletim de Urna (Apuração Secreta)"):
    st.write(f"**Total para Lula:** {st.session_state.votos_lula} votos")
    st.write(f"**Total para Bolsonaro:** {st.session_state.votos_bolsonaro} votos")
    st.write(f"**Total de votos nulos:** {st.session_state.votos_nulos} votos")
    st.write(f"**Total para o STF:** ZERO votos.")
    st.write(f"**Total de votos válidos:** {st.session_state.votos_lula + st.session_state.votos_bolsonaro} votos")
    
    st.write("---")
    st.write("**Histórico real de intenções digitadas:**", st.session_state.historico_votos)