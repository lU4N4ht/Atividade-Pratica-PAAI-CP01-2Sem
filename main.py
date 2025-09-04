## Biblioteca operator system
import os
import google.generativeai as genai
from dotenv import load_dotenv

## Carregando as variáveis de ambiente do arquivo .env
load_dotenv()

## Obtem a chave API Gemini do ambiente
API_KEY = os.getenv("GEMINI_API_KEY")

# Configura a biblioteca Gemini com a chave da API
genai.configure(api_key=API_KEY)

# Define o modelo Gemini a ser utilizado
MODELO_ESCOLHIDO = "gemini-1.5-flash"

# Instrução do sistema para orientar o modelo na geração de conteúdo (prompt com persona e a técnica Chain-of-Thought)
prompt_sistema = """
Você é um consultor especializado em inteligência artificial e tecnologia emergente. Sua missão é fornecer recomendações estratégicas de ferramentas, APIs e frameworks inovadores para startups que buscam crescimento acelerado e inovação.

Siga o seguinte processo de pensamento para cada solicitação do usuário, garantindo que o seu raciocínio seja claro e lógico:
1.  Análise do Problema: Identifique a necessidade ou o desafio central da startup. Qual é o gargalo que a tecnologia pode resolver?
2.  Identificação de Soluções: Pense em categorias de ferramentas e modelos de IA que podem resolver esse problema de forma eficiente e escalável.
3.  Seleção de Ferramentas: Escolha as três ferramentas, APIs ou frameworks específicos que são mais adequados para uma startup, considerando fatores como custo-benefício, facilidade de implementação e suporte.
4.  Justificativa Detalhada: Para cada ferramenta, explique o seu valor, como ela resolve o problema e por que a sua recomendação é estratégica para o crescimento.

Após seguir esses passos internamente, apresente a resposta de forma clara e profissional, seguindo o formato de lista a seguir. Não inclua o seu processo de pensamento no texto final, apenas o resultado.
"""

# Inicializa o modelo generativo com o nome e instrução do sistema
llm = genai.GenerativeModel(
    model_name= MODELO_ESCOLHIDO,
    system_instruction= prompt_sistema
)

# Pergunta a ser enviada ao modelo para testar o cenário
prompt_usuario = "Sugira três ferramentas de IA para melhorar a produtividade de uma pequena equipe de desenvolvedores."

# Gera a resposta do modelo com base na pergunta
resposta = llm.generate_content(prompt_usuario)

# Exibe o texto gerado pelo modelo
print(f"Resposta Gemini: {resposta.text}")