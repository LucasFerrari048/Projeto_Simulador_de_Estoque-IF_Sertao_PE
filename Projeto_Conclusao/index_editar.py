import customtkinter as ctk
import tkinter as tk
from CTkMessagebox import CTkMessagebox
import json
import os

# =================================================================
# BLOCO 1: CONFIGURAÇÕES E CORES
# =================================================================
ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

COR_BRANCO = "#FFFFFF"
COR_VERMELHO = "#B90000"
COR_VERDE = "#00B11B"
COR_AMARELO = "#C3B952"

class App(ctk.CTkToplevel):
    def __init__(self, parent=None, dados_produto=None):
        super().__init__(parent)
        
        # --- Captura de Dados Inicial ---
        self.parent = parent
        # Garante que o SKU seja uma string limpa para a busca não falhar
        self.sku_original = str(dados_produto[0]).strip() if dados_produto else None
        
        self.attributes("-topmost", True)
        self.title("Edição de Produtos")
        self.geometry("450x580")

        # --- Fontes ---
        self.FONTE_TITULO = ctk.CTkFont(family="Helvetica", size=22, weight="bold", slant="italic")
        self.FONTE_LETRAS = ctk.CTkFont(family="Arial", size=17)
        self.FONTE_LETRAS_DOIS = ctk.CTkFont(family="Calibri", size=17, weight="bold")

        self.criar_layout(dados_produto)

# =================================================================
# BLOCO 2: INTERFACE GRÁFICA (WIDGETS)
# =================================================================
    def criar_layout(self, dados_produto):
        self.main_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.main_frame.pack(fill="both", expand=True, padx=20, pady=10)

        titulo = ctk.CTkLabel(self.main_frame, text="Editar Produtos 📝", font=self.FONTE_TITULO)
        titulo.pack(pady=(10, 20))

        # --- Campos de Entrada ---
        # Nome
        ctk.CTkLabel(self.main_frame, text="Nome do Produto:", font=self.FONTE_LETRAS).pack(anchor="w")
        self.caixa_nome = ctk.CTkEntry(self.main_frame, width=400, height=35)
        self.caixa_nome.pack(pady=(2, 12))

        # SKU (Identificador único - Bloqueado)
        ctk.CTkLabel(self.main_frame, text="SKU Informado:", font=self.FONTE_LETRAS).pack(anchor="w")
        self.caixa_sku = ctk.CTkEntry(self.main_frame, width=400, height=35)
        self.caixa_sku.pack(pady=(2, 12))

        # Categoria
        ctk.CTkLabel(self.main_frame, text="Categoria Informada:", font=self.FONTE_LETRAS).pack(anchor="w")
        self.caixa_categoria = ctk.CTkEntry(self.main_frame, width=400, height=35)
        self.caixa_categoria.pack(pady=(2, 12))

        # Preço
        ctk.CTkLabel(self.main_frame, text="Preço Informado:", font=self.FONTE_LETRAS).pack(anchor="w")
        self.caixa_preco = ctk.CTkEntry(self.main_frame, width=400, height=35)
        self.caixa_preco.pack(pady=(2, 12))

        # Validade
        ctk.CTkLabel(self.main_frame, text="Validade (AAAA-MM-DD):", font=self.FONTE_LETRAS).pack(anchor="w")
        self.caixa_validade = ctk.CTkEntry(self.main_frame, width=200, height=35)
        self.caixa_validade.pack(pady=(2, 20), anchor="w")

        # --- Botões ---
        frame_botoes = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_botoes.pack(fill="x", side="bottom", pady=10)

        ctk.CTkButton(frame_botoes, text="Salvar ✔️", fg_color=COR_VERDE, width=100, font=self.FONTE_LETRAS_DOIS,
                      command=self.backups_cadastro_JSON).pack(side="right", padx=5)

        ctk.CTkButton(frame_botoes, text="Cancelar ❌", fg_color=COR_AMARELO, width=100, font=self.FONTE_LETRAS_DOIS,
                      command=self.destroy).pack(side="right", padx=5)

        ctk.CTkButton(frame_botoes, text="Excluir 🗑️", fg_color=COR_VERMELHO, width=100, font=self.FONTE_LETRAS_DOIS,
                      command=self.acao_excluir).pack(side="left", padx=5)

        # Preenche os campos se houver dados selecionados
        if dados_produto:
            self.preencher_dados(dados_produto)

    def preencher_dados(self, dados):
        """ Distribui os dados da tabela para as caixas corretas """
        # Limpa as caixas antes de inserir para não duplicar texto
        self.caixa_sku.delete(0, 'end')
        self.caixa_nome.delete(0, 'end')
        self.caixa_categoria.delete(0, 'end')
        self.caixa_preco.delete(0, 'end')
        self.caixa_validade.delete(0, 'end')

        # Insere seguindo a ordem exata da Treeview do index.py
        self.caixa_sku.insert(0, str(dados[0]))        # ID/SKU
        self.caixa_nome.insert(0, str(dados[1]))       # Nome
        self.caixa_categoria.insert(0, str(dados[2]))  # Categoria
        self.caixa_preco.insert(0, str(dados[4]))      # Preço (Índice 4 na tabela)
        self.caixa_validade.insert(0, str(dados[5]))   # Validade (Índice 5 na tabela)
        
        # Bloqueia o SKU
        self.caixa_sku.configure(state="disabled")

# =================================================================
# BLOCO 3: LÓGICA DE SALVAMENTO E EXCLUSÃO
# =================================================================
    def backups_cadastro_JSON(self):
        """ Localiza o produto no JSON e atualiza os dados """
        pasta_script = os.path.dirname(os.path.abspath(__file__))
        caminho_json = os.path.join(pasta_script, "backup_produto.json")

        try:
            if os.path.exists(caminho_json):
                with open(caminho_json, "r", encoding="utf-8") as f:
                    lista_produtos = json.load(f)

                
                sku_procurado = self.sku_original.strip().zfill(3) # Transforma "4" em "004"
                encontrado = False

                for p in lista_produtos:
    # ADICIONE ESTA LINHA ABAIXO PARA DEBUGAR:
                    sku_arquivo = str(p.get("sku_produto")).strip().zfill(3)
                    print(f"Comparando: Arquivo({sku_arquivo}) com Buscado({sku_procurado})")
        # ... resto do código
                for p in lista_produtos:
                    # Compara garantindo que ambos são strings limpas
                    if str(p.get("sku_produto")).strip() == sku_procurado:
                        p["nome_produto"] = self.caixa_nome.get()
                        p["categoria_produto"] = self.caixa_categoria.get()
                        p["preco_produto"] = self.caixa_preco.get()
                        p["data_validade"] = self.caixa_validade.get()
                        encontrado = True
                        break

                if encontrado:
                    with open(caminho_json, "w", encoding="utf-8") as f:
                        json.dump(lista_produtos, f, indent=4, ensure_ascii=False)
                    
                    CTkMessagebox(title="Sucesso", message="Produto atualizado com sucesso!", icon="info")
                    self.destroy()
                else:
                    CTkMessagebox(title="Erro", message=f"SKU {sku_procurado} não encontrado no banco de dados.", icon="cancel")
            else:
                CTkMessagebox(title="Erro", message="Arquivo de banco de dados não localizado.", icon="cancel")

        except Exception as e:
            CTkMessagebox(title="Erro Fatal", message=f"Falha ao salvar: {e}", icon="cancel")

    def acao_excluir(self):
        """ Reutiliza a lógica de exclusão do arquivo principal """
        confirmar = CTkMessagebox(title="Confirmar", message="Deseja realmente excluir este produto?", 
                                  icon="question", option_1="Sim", option_2="Não")
        
        if confirmar.get() == "Sim":
            # Chama a função excluir que já existe no seu index.py
            self.parent.excluir_produto()
            self.destroy()