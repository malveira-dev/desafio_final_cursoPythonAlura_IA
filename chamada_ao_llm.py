from openai import OpenAI

client_openai = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio",
)

def recebe_linha_e_retorna_json(linha):
    resposta_do_llm = client_openai.chat.completions.create(
        model="google/gemma-3-1b",
        messages=[
            {"role": "system", 
            "content": """Você é um especialista em analise de dados e cinversão de dados para JSON.
            você recebrá um alinha de texto que é uma resenha de um aplicativo em um marketplace onile.
            Eu quero que você análise essa resenha, e me retorne um JSON com as seguintes chaves 
            - 'usuario': o nome do usuário que fez a resenha
            - 'resenha original': a resenha no idioma original que você recebeu
            - 'resenha_pt': a resenha traduzida para o português deve estar sempre em língua portuguesa
            - 'avaliacao': a avaliação se essa resenha foi 'Positiva', 'Negativa' ou 'Neutra (apenas uma dessas opçôes)'
            
            Exemplo de entrada:
            '879485937$Jhon Myers$'aime bien cette application, elle est très utile et facile à utiliser!'

            Exemplo de saída:
            {
                "usuario": "$Jhon Myers",
                "resenha original": "aime bien cette application, elle est très utile et facile à utiliser!",
                "resenha_pt": "Gosto muito deste aplicativo, é muito útil e fácil de usar!",
                "avaliacao": "Positiva"
            }

            Regra importante: Você deve responder APENAS com o JSON, sem nenhum outro texto além do JSON.
            """,},

            {"role": "user", 
            "content": f"Resenha: {linha}"},
        ],
        temperature=0.0
    )

    resposta = resposta_do_llm.choices[0].message.content.replace("```json", "").replace("```", "")
    print(resposta)
    return resposta
