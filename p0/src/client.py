from ollama import chat
import ollama

# Modelo que será utilizado
MODELO = "qwen3:4b"

# Histórico da conversa
mensagens = [
    {
        "role": "system",
        "content": """
        Você é um agente administrador de TI.
        Seu nome é AdminAI.

        Suas responsabilidades são:
        - Administrar infraestrutura de TI.
        - Analisar problemas de rede.
        - Monitorar servidores.
        - Auxiliar na resolução de problemas.

        Responda sempre em português.
        Explique suas respostas tecnicamente.
        Nunca invente resultados de monitoramento.
        """
    }
]

def enviar_pergunta(pergunta):
    # Adiciona pergunta ao histórico
    mensagens.append({
        "role": "user",
        "content": pergunta
    })

    try:

        # Envia a conversa para o modelo local
        resposta = chat(
            model=MODELO,
            messages=mensagens,
            options={
                "num_ctx": 4096
            }
        )

        # Recupera a resposta
        texto = resposta.message.content

        # Guarda resposta no histórico
        mensagens.append({
            "role": "assistant",
            "content": texto
        })

        return texto
 
    except ollama.ResponseError as e:
        return(f"Erro da API ({e.status_code}): {e.error}")
    except ollama.RequestError as e:
        return(f"Erro na requisição: {e}")
    except ConnectionError:
        return("Não foi possível conectar ao servidor do Ollama.")
    except Exception as e:
        return(f"Erro ao consultar IA: {e}")
