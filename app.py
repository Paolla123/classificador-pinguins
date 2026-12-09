from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Classificador de Pinguins', page_icon='🐧', layout='centered')

@st.cache_resource
def carregar_modelo():
    return joblib.load(Path(__file__).resolve().parent / 'modelo_pinguins.joblib')

st.title('🐧 Classificador de Espécies de Pinguins')
st.write('Identifique uma das três espécies da base Palmer Penguins a partir de quatro medidas físicas.')
try:
    modelo = carregar_modelo()
except Exception as erro:
    st.error('Não foi possível carregar o modelo. Confira o arquivo e as dependências.')
    st.exception(erro)
    st.stop()

with st.sidebar:
    st.header('Sobre o projeto')
    st.write('Classificação multiclasse supervisionada com StandardScaler e KNN (5 vizinhos).')
    st.metric('Acurácia no teste', '100%')
    st.metric('Validação cruzada (média)', '98,17%')
    st.caption('Resultados do notebook: 69 registros de teste e cinco rodadas de validação cruzada. Não garantem acertos futuros.')
    st.markdown('[Fonte dos dados: Palmer Penguins](https://allisonhorst.github.io/palmerpenguins/)')

with st.form('medidas'):
    st.subheader('Características físicas')
    a,b = st.columns(2)
    with a:
        comprimento = st.number_input('Comprimento do bico (mm)', 32.1, 59.6, 46.5, 0.1, format='%.1f')
        nadadeira = st.number_input('Comprimento da nadadeira (mm)', 172, 231, 220, 1)
    with b:
        profundidade = st.number_input('Profundidade do bico (mm)', 13.1, 21.5, 14.5, 0.1, format='%.1f')
        massa = st.number_input('Massa corporal (g)', 2700, 6300, 5100, 50)
    st.caption('Os limites correspondem às faixas observadas na base estudada.')
    enviado = st.form_submit_button('Classificar pinguim', type='primary', use_container_width=True)

if enviado:
    dados = pd.DataFrame({'bill_length_mm':[comprimento], 'bill_depth_mm':[profundidade], 'flipper_length_mm':[nadadeira], 'body_mass_g':[massa]})
    try:
        especie = modelo.predict(dados)[0]
        votos = modelo.predict_proba(dados)[0] * 100
        st.success(f'Espécie prevista: {especie}')
        nomes = {'Adelie':'Pygoscelis adeliae', 'Chinstrap':'Pygoscelis antarcticus', 'Gentoo':'Pygoscelis papua'}
        st.write(f'Nome científico: *{nomes[especie]}*')
        st.subheader('Distribuição dos votos do KNN')
        tabela = pd.DataFrame({'Espécie':modelo.classes_, 'Votos (%)':votos})
        st.bar_chart(tabela.set_index('Espécie'))
        st.dataframe(tabela, hide_index=True, use_container_width=True)
        st.caption('Os percentuais representam votos dos cinco vizinhos, não probabilidades calibradas nem garantia de acerto.')
    except Exception as erro:
        st.error('Não foi possível realizar a classificação.')
        st.exception(erro)

with st.expander('Como funciona o modelo?'):
    st.write('O pipeline padroniza as quatro medidas e identifica os cinco registros de treinamento mais próximos. A espécie com mais votos é a previsão.')
    st.write('A aplicação reconhece somente Adelie, Chinstrap e Gentoo. Mesmo medidas dentro das faixas podem representar combinações incomuns. Uso acadêmico, sem validação externa.')
