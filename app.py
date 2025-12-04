import streamlit as st
from transformers import pipeline

# --- 1. CONFIGURAÇÃO INICIAL (Modelo e Pipeline) ---
# **Substitua este modelo pelo que você escolher para PT-BR!**
MODEL_NAME = "recogna-nlp/ptt5-base-summ" # Exemplo de modelo PT-BR
@st.cache_resource # Cacheia o carregamento do modelo para performance
def load_summarizer():
    # Inicializa o pipeline de sumarização
    # task='summarization' ou 'text2text-generation' dependendo do modelo
    summarizer = pipeline("summarization", model=MODEL_NAME)
    return summarizer

# Carrega o modelo (Aparecerá a mensagem "Running...")
summarizer = load_summarizer()

# --- 2. LAYOUT DA INTERFACE (Streamlit) ---
st.set_page_config(page_title="Gerador de Resumos em PT-BR", layout="wide")

## 🚀 Gerador de Resumos Inteligente em Português-BR
st.title("🇧🇷 Gerador de Resumos Inteligente em Português-BR")
st.markdown("""
Esta ferramenta utiliza um modelo de **Processamento de Linguagem Natural (PLN)** avançado
para condensar longos artigos ou textos em resumos curtos e informativos.
""")
st.info("💡 **Instruções:** Cole o texto que deseja resumir na caixa abaixo e clique em 'Gerar Resumo'.")

st.markdown("---")

# 2.1 Entrada do Usuário
text_input = st.text_area(
    "📝 **Texto para Sumarizar**",
    height=300,
    placeholder="Cole seu artigo, notícia ou texto longo aqui. Ex: 'O Streamlit é um framework de código aberto que permite ...'"
)

# 2.2 Configuração (Tamanho Máximo do Resumo)
max_length = st.slider(
    "📏 **Tamanho Máximo do Resumo (em tokens)**",
    min_value=50,
    max_value=2000,
    value=100,
    step=10
)

# 2.3 Botão de Ação
if st.button("✨ Gerar Resumo", type="primary") and text_input:
    # 2.4 Processamento (Execução do Modelo)
    with st.spinner('⏳ Processando... O modelo está gerando o seu resumo. Aguarde um momento...'):
        try:
            # Chama o modelo de sumarização
            summary = summarizer(
                text_input,
                max_length=max_length,
                min_length=int(max_length * 0.4), # Mínimo 40% do máximo
                do_sample=False # Para resultados mais determinísticos
            )[0]['summary_text']

            # 2.5 Saída do Resumo
            st.markdown("---")
            st.subheader("✅ Resumo Gerado")
            st.success(summary)
            
        except Exception as e:
            st.error(f"Ocorreu um erro no processamento: {e}")
            st.warning("Certifique-se de que o texto não é muito curto ou muito longo para o modelo.")

elif st.button("✨ Gerar Resumo", type="primary") and not text_input:
    st.warning("Por favor, cole um texto na caixa de entrada para gerar o resumo.")