import csv

CSV_ARQUIVO = 'estoque.csv'

def salvar_estoque_csv(estoque, nome_arquivo):
    with open(nome_arquivo, mode='w', newline='', encoding='utf-8') as arquivo:
        campos = ['id', 'nome', 'categoria', 'quantidade', 'preco'] 
        escritor = csv.DictWriter(arquivo, fieldnames=campos)
        escritor.writeheader()  
        for produto in estoque:
            escritor.writerow(produto)
    print(f"Estoque salvo em {nome_arquivo}")

def carregar_estoque_csv(nome_arquivo):
    estoque = []
    try:
        with open(nome_arquivo, mode='r', newline='', encoding='utf-8') as arquivo:
            leitor = csv.DictReader(arquivo)
            for linha in leitor:
                produto = {
                    'id': int(linha['id']),
                    'nome': linha['nome'],
                    'categoria': linha['categoria'],
                    'quantidade': int(linha['quantidade']),
                    'preco': float(linha['preco'])
                }
                estoque.append(produto)
    except FileNotFoundError:
        print(f"Arquivo {nome_arquivo} ainda não existe.")
    return estoque

def cadastrar_produto(estoque):
    while True:
        id_input = input("Digite o id do produto (ou deixe vazio para cancelar): ")
        if id_input.strip() == "":
            print("Cadastro cancelado.")
            return 
        try:
            id = int(id_input)
        except ValueError:
            print("ID inválido. Digite um número inteiro!")
            continue
        if any(produto['id'] == id for produto in estoque):
            print("Produto com este id já cadastrado.")
            continue  
        break 
    nome = input("Digite o nome do produto: ")
    categoria = input("Digite a categoria do produto: ")
    quantidade = int(input("Digite a quantidade em estoque: "))
    preco = float(input("Digite o preço por unidade: "))
    produto = {"id": id, "nome": nome, "categoria": categoria, "quantidade": quantidade, "preco": preco}
    estoque.append(produto)
    print("Produto cadastrado com sucesso!")


def listar_produtos(estoque):
    for produto in estoque:
        print(f"Id: {produto['id']} | Nome: {produto['nome']} | Categoria: {produto['categoria']} | Quantidade: {produto['quantidade']} | Preço: {produto['preco']}")

def listar_categoria(estoque):
    filtro_categoria = input("Digite a categoria que deseja filtrar: ")
    for produto in estoque:
        if(produto['categoria']== filtro_categoria):
            print(f"Id: {produto['id']} | Nome: {produto['nome']} | Quantidade: {produto['quantidade']} | Preço: {produto['preco']}")

def atualizar_produto(estoque):
    id_produto_input = input("Digite o id do produto (ou deixe vazio para cancelar): ")
    if id_produto_input.strip() == "":
        return
    try: 
        id_produto = int(id_produto_input)
    except ValueError:
        print("ID inválido. Digite um número inteiro!")
        return
    
    for produto in estoque:
        if(id_produto == produto['id']):
            produto['nome'] = input("Digite o novo nome para o produto: ")
            produto['categoria'] = input("Digite a nova categoria para o produto: ")
            produto['quantidade'] = int(input("Digite a nova quantidade presente no estoque: "))
            produto['preco'] = float(input("Digite o novo preço para o produto: "))


def deletar_produto(estoque):
    id_produto_input = input("Digite o id do produto (ou deixe vazio para cancelar): ")
    if id_produto_input.strip() == "":
        return
    try: 
        id_produto = int(id_produto_input)
    except ValueError:
        print("ID inválido. Digite um número inteiro!")
        return
    
    for produto in estoque:
        if(id_produto == produto['id']):
            produto_deletado = produto
    
    estoque.remove(produto_deletado)

def total_estoque(estoque):
    valor_total = 0
    for produto in estoque:
        valor_total += produto['quantidade'] * produto['preco']
    print(f"O valor total do estoque é: R${valor_total}")


def main():
    
    estoque = carregar_estoque_csv(CSV_ARQUIVO)
    print("Bem vindo ao sistema de controlhe de estoque da papelaria!")
    while(True): 
        print("Digite a opção que deseja realizar:")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Listar por categoria")
        print("4 - Atualizar  produto")
        print("5 - Deletar produto")
        print("6 - Somar valor do estoque")
        print("7 - Salvar estoque em arquivo csv")
        print("8 - Sair")
        opc = int(input())

        if(opc == 1):
            cadastrar_produto(estoque)
        
        elif(opc == 2):
            listar_produtos(estoque)
        
        elif(opc == 3):
            listar_categoria(estoque)

        elif(opc == 4):
            atualizar_produto(estoque)

        elif(opc == 5):
            deletar_produto(estoque)

        elif(opc == 6):
            total_estoque(estoque)

        elif(opc == 7):
            salvar_estoque_csv(estoque, CSV_ARQUIVO)

        elif(opc == 8):
            break

        else:
            print("Opção inválida!")

        

if __name__ == "__main__":
    main()
        