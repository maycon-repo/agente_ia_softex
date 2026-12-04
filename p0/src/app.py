from client import enviar_pergunta

print("===================================")
print("       ADMIN AI - AGENTE TI")
print("===================================")

while True:

    pergunta = input("\nVocê: ")

    if pergunta.lower() in ["sair", "exit"]:
        print("Encerrando agente...")
        break
    
    texto = enviar_pergunta(pergunta)
    print("\nAdminAI:", texto)