from client import enviar_pergunta

print("===================================")
print("       ADMIN AI - AGENTE TI")
print("===================================")

while True:

    pergunta = input("\nVocê: ").strip()

    # Verifica se o usuário deseja encerrar o programa
    if pergunta.lower() in ["sair", "exit", "quit"]:
        print("Encerrando agente...")
        break
    # Verifica se a pergunta está vazia
    elif not pergunta:
        continue
    
    texto = enviar_pergunta(pergunta)
    print("\nAdminAI:", texto)