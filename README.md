# Plataforma de Avaliação Online — Projetos Agropecuários

Aplicação Streamlit para prova objetiva com:

- tela inicial com orientações;
- limite de 1 hora;
- uma questão por tela;
- tentativa única por matrícula;
- nota automática ao final;
- painel do professor protegido por senha;
- exportação de resultados em CSV.

## Rodar localmente

```cmd
pip install -r requirements.txt
streamlit run app.py
```

## Rodar no Render

Use o arquivo `render.yaml` ou crie manualmente um Web Service com:

Build Command:

```cmd
pip install -r requirements.txt
```

Start Command:

```cmd
streamlit run app.py --server.port $PORT --server.address 0.0.0.0 --server.headless true
```

Configure a variável de ambiente:

```text
ADMIN_PASSWORD=sua_senha_aqui
```

## Observação sobre resultados

Em hospedagem gratuita, o armazenamento local pode ser apagado quando o serviço reinicia. Para aplicação oficial, use um disco persistente no Render ou conecte a aplicação a Google Sheets, Supabase ou outro banco externo.
