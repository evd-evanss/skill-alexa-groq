# Modelo de Skill Alexa para integrar a Groq
Use modelos LLM via Groq na Alexa 😊

# Instruções
- Crie uma conta na Groq e gere sua API Key: https://console.groq.com/keys
- Garanta que sua conta esteja habilitada para uso da API no console da Groq.

O custo é por uso e pode variar conforme modelo e volume de tokens.

- Crie uma Skill Alexa-hosted (Python) na Alexa: https://developer.amazon.com/alexa/console/ask/create-new-skill
  - Name your Skill: Escolha um nome de sua preferência (Ex: Assistente Groq)
  - Choose a primary locale: Portuguese (BR)
  - Em tipo de experiência selecione: Other > Custom > Alexa-hosted (Python)
  - Hosting region: Pode deixar o padrão (US East (N. Virginia))
  - Templates: Clique em Import Skill
  - Insira o endereço: https://github.com/alexandremendoncaalvaro/skill-alexa-chatgpt4.git](https://github.com/evd-evanss/skill-alexa-groq)

- Vá na aba "Code"
- Configure a chave da Groq (recomendado via variável de ambiente):
  - No console (Alexa/AWS), crie a variável de ambiente `GROQ_API_KEY` com sua chave.
  - Alternativamente, edite `lambda/lambda_function.py` e substitua o fallback:
  ```python
  groq_api_key = os.environ.get("GROQ_API_KEY") or "SUA-CHAVE-GROQ-AQUI"
  ```

- Modifique no mesmo arquivo (`lambda/lambda_function.py`) o modelo de sua preferência:
  ```python
  MODEL = "llama3-70b-8192"
  ```
  Veja modelos disponíveis na Groq: https://console.groq.com/docs/models

- Salve as alterações
- Faça Build do Modelo e Deploy do Código

- Seja feliz!
