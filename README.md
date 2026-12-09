# Classificador de Pinguins

Aplicação acadêmica Streamlit que utiliza o pipeline KNN já treinado.

## Executar no Windows
Abra o terminal na pasta extraída. Use preferencialmente Python 3.12 ou 3.13 compatível com as dependências originais.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Teste inicial: 46.5 mm, 14.5 mm, 220 mm, 5100 g → Gentoo.

## Publicar
Envie app.py, modelo_pinguins.joblib e requirements.txt ao mesmo repositório GitHub. No https://share.streamlit.io/ crie um app apontando para app.py. Se houver falha de dependências, confira as versões no Colab e a versão Python selecionada. Não substitua a versão do scikit-learn sem verificar o modelo.

## Limitações
As métricas são as informadas no notebook. O app não foi executado integralmente no ambiente de criação do pacote, pois Streamlit não está instalado nele. O modelo foi carregado e testado com uma versão diferente de scikit-learn, que emitiu aviso de compatibilidade. O requirements original foi preservado. Carregue somente arquivos joblib confiáveis.
