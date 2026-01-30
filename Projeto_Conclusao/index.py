try:
    import customtkinter as ctk
except Exception as e:
    raise SystemExit("customtkinter não encontrado. Instale com: pip install customtkinter") from e

import tkinter as tk
import index_cadastro
import index_editar
import json
import os
from tkinter import font
from tkinter import ttk
from CTkMessagebox import CTkMessagebox
from tkinter import messagebox
from datetime import datetime


# --- Configuração Inicial:
ctk.set_appearance_mode("Dark")  
ctk.set_default_color_theme("blue") 

# List para Salvar os Códigos:
BACKUPS_DA_TABELA = []

pasta_atual = os.path.dirname(os.path.abspath(__file__))

bd_produtos = os.path.join(pasta_atual, "backup_produto.json")
historico_movimentacao = os.path.join(pasta_atual, "historico_movimentacoes.json")

print(f"Banco de dados carregado de: {bd_produtos}")

# --- Cores personalizadas baseadas na sua imagem -------

COR_FUNDO_SIDEBAR = "#1E1E1E" 
COR_DESTAQUE = "#00E5FF"      
COR_TEXTO_INATIVO = "#B0B0B0" 
COR_AZUL_ILUMINOSO = "#2521FF"
COR_VERMELHO = "#B71212" 
COR_VERDE = "#1DA00F"
COR_BRANCO =  "#FFFFFF"
COR_CINZA = "#3F3F3F"
COR_PRETA = "#000000"

#--------------------------------------------------------

class App(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.var_sku_atual = tk.StringVar(value="")
        self.var_nome_atual = tk.StringVar(value="")
        self.var_validade_atual = tk.StringVar(value="") 

# --- Configuração da janela principal ---------------------------------------------------------------------------------
        self.title("Sistema de Estoque")
        self.geometry("900x600")


        # Configura o layout principal (2 colunas):
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # --- Letras com cores personalizadas baseadas na sua imagem -------------------------------
        self.FONTE_TITULO = ctk.CTkFont(family="Helvetica", size=22, weight="bold", slant="italic")
        self.FONTE_LETRAS = ctk.CTkFont(family="Arial", size=18, weight="normal")
        self.FONTE_LETRAS_DOIS = ctk.CTkFont(family="Calibri", size=18, weight="bold")
        self.FONTE_LETRAS_TRES = ctk.CTkFont(family="Calibri", size=20, weight="bold")
        #-------------------------------------------------------------------------------------------

        # Área de conteúdo principal:
        self.main_frame = ctk.CTkFrame(self, corner_radius=0)
        self.main_frame.grid(row=0, column=1, sticky="nsew")
        
        self.criar_sidebar()

    # --- Configuração da Divisão de janela ---------------------------------------------------------------------------
    def criar_sidebar(self):
        # --- Frame da Sidebar -----------------------------------------------------------------------------
        self.sidebar_frame = ctk.CTkFrame(self, width=220, corner_radius=0, fg_color=COR_FUNDO_SIDEBAR)
        self.sidebar_frame.grid(row=0, column=0, sticky="nsew")
        self.sidebar_frame.grid_propagate(False) 

        # --- Logo (Topo) ----------------------------------------------------------------------------------
        self.logo_label = ctk.CTkLabel(self.sidebar_frame, text=" ☰ STOCK KEEPER", text_color=COR_AZUL_ILUMINOSO, 
                                       font=ctk.CTkFont(size=18, weight="bold"),
                                       anchor="w")
        self.logo_label.pack(padx=20, pady=(30, 40), fill="x")

        # --- Botões de Navegação Do Menu ------------------------------------------------------------------
        self.botoes_menu = []

        # --- Função auxiliar para criar os botões de forma padronizada: -----------
        self.criar_botao_menu("🏠 Dashboard", "dashboard")
        self.criar_botao_menu("📦 Inventário", "inventario")
        self.criar_botao_menu("⇆ Movimentações", "movimentacoes")
        self.criar_botao_menu("📊 Relatórios", "relatorios")
                
        # --- Espaçador para empurrar as configurações para baixo: -----------------
        spacer = ctk.CTkLabel(self.sidebar_frame, text="", height=100)
        spacer.pack(fill="y", expand=True)

        self.criar_botao_menu("⚙ Configurações", "configuracoes")

        for btn in self.botoes_menu:
            if getattr(btn, 'nome_id', None) == 'inventario':
                self.selecionar_botao(btn)
                break
        #---------------------------------------------------------------------------   

    # --- Configuração dos Botões do Menu -----------------------------------------------------------------------------
    def criar_botao_menu(self, texto_com_icone, nome_identificador):
        """Cria um botão de navegação com o estilo padrão."""
        btn = ctk.CTkButton(self.sidebar_frame, 
                            text=texto_com_icone,
                            fg_color="transparent", 
                            text_color=COR_TEXTO_INATIVO,
                            hover_color=("#2C2C2C"), 
                            anchor="w",
                            height=45,
                            font=ctk.CTkFont(size=16),
                            command=lambda: self.selecionar_botao(btn))
        
        btn.pack(padx=10, pady=5, fill="x")
        btn.nome_id = nome_identificador
        self.botoes_menu.append(btn)
        return btn

    # --- Configuração SELEÇÃO dos Botões do Menu ---------------------------------------------------------------------
    def selecionar_botao(self, botao_clicado):
        """Função chamada quando um botão é clicado."""
        
        for btn in self.botoes_menu:
            btn.configure(fg_color="transparent", text_color=COR_TEXTO_INATIVO)
        
        botao_clicado.configure(fg_color=COR_DESTAQUE, text_color="black")
        
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if botao_clicado.nome_id == "dashboard":
            self.funcao_dashboard()
        elif botao_clicado.nome_id == "inventario":
            self.funcao_inventario()
        elif botao_clicado.nome_id == "movimentacoes":
            self.funcao_movimentacoes()
        elif botao_clicado.nome_id == "relatorios":
            self.funcao_relatorios()
        elif botao_clicado.nome_id == "configuracoes":
            self.funcao_configuracoes()

        print(f"Navegou para: {botao_clicado.nome_id}")

#--------------------------------------------- FUNÇÃO DE TELA DE DASHBOARD---------------------------------------------
    def funcao_dashboard(self):
        titulo_inicia = ctk.CTkLabel(self.main_frame, 
                                     text="PAINEL PRINCIPAL  🖥 ", 
                                     font=self.FONTE_TITULO, 
                                     text_color=COR_BRANCO) 
        titulo_inicia.pack(pady=50)        

#--------------------------------------------- FUNÇÃO DE TELA DE INVENTÁRIO -------------------------------------------
    def funcao_inventario(self):
        frame_busca = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_busca.pack(padx=20, pady=20, side="top", fill="x")

        self.titulo_inicia = ctk.CTkLabel(frame_busca,
                         text="CONTROLE DE ESTOQUE 🏷️ ",
                         font=self.FONTE_TITULO,
                         text_color=COR_BRANCO)
        self.titulo_inicia.pack(padx= 5,pady=20, side="left")

  
        self.btn_novo_produto = ctk.CTkButton(frame_busca, text="➕ Novo Produto",
                          text_color=COR_PRETA,
                          fg_color=COR_DESTAQUE,
                          font=self.FONTE_LETRAS_DOIS,
                          width=80,
                          height=35,
                          command=self.funcao_cadastro)
        self.btn_novo_produto.pack(side="right", padx=20, pady=5)
    

        frame_busca_dois = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_busca_dois.pack(padx=15, pady=10, side="top", fill="x")

        self.caixa_pesquisa = ctk.CTkEntry(frame_busca_dois,
                                      placeholder_text="Digite o nome, código do produto, preço de venda",
                                      width=350, 
                                      height=30)
        self.caixa_pesquisa.pack(side="left", padx=8, pady=5)
        self.caixa_pesquisa.bind("<KeyRelease>", self.pesquisar_produto)
        # --- CORREÇÃO AQUI ---
        # --- BLINDAGEM CONTRA O ERRO DE BAD WINDOW PATH ---
        def dar_foco_seguro():
            try:
                if self.caixa_pesquisa.winfo_exists():
                    self.caixa_pesquisa.focus_force()
            except Exception:
                pass

        # Aguarda 100 milissegundos para garantir que a transição de janelas terminou
        self.after(300, dar_foco_seguro)

        #----------------------------------------------------------------------------------
        btn_Buscar = ctk.CTkButton(frame_busca_dois, text="🔍",
                                    text_color=COR_DESTAQUE,
                                    fg_color=COR_CINZA,
                                    font=self.FONTE_LETRAS,
                                    width=70,
                                    command=self.pesquisar_produto)
        btn_Buscar.pack(side="left", padx=3, pady=5)
        
        #--- Sub-Função de Teste para o Modulo de FILTRO DE TODOS -------------------------
        def Filtro_todos():
            print(self.caixa_pesquisa.get())

        #----------------------------------------------------------------------------------

        btn_Todos = ctk.CTkButton(frame_busca_dois, text="Todos",
                                   text_color=COR_DESTAQUE,
                                   fg_color=COR_CINZA,
                                   font=self.FONTE_LETRAS,
                                   width=85,
                                   command=Filtro_todos)
        btn_Todos.pack(side="left", pady=8)

        #--- Sub-Função de Teste para o Modulo de FILTRO DE CATEGORIAS --------------------        
        def Filtro_categorias():
            print(self.caixa_pesquisa.get())

        #----------------------------------------------------------------------------------

        btn_Categorias = ctk.CTkButton(frame_busca_dois, text="Categorias",
                                   text_color=COR_DESTAQUE,
                                   fg_color=COR_CINZA,
                                   font=self.FONTE_LETRAS,
                                   width=110,
                                   command=Filtro_categorias)
        btn_Categorias.pack(side="left", pady=8, padx=3)


        # --- Frame da Tabela -------------------------------------------------------------
        frame_tabela = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_tabela.pack(padx=20, pady=15, fill="both", expand=True)
        #----------------------------------------------------------------------------------

        Coluna_tabela = ("ID_produto", "Nome_produto", "Categoria_produto", "Quantidade_produto", "Preco_produto", "Validade_produto")
        

        # --- Estilização da Tabela (Modo Escuro) --------------------------------------
        style = ttk.Style()
        style.theme_use("default") 

        # --- Configura as Cores da Tabela (Linhas):
        style.configure("Treeview",
                        background="#242424",       # Cor de Fundo (Cinza Escuro)
                        fieldbackground="#242424",  # Cor de Fundo da área vazia
                        foreground="white",         # Cor da Letra
                        rowheight=30,               # Altura da linha
                        borderwidth=0)              # Remove bordas brancas

        # --- Configura a Cor da Seleção (Quando clica na linha):
        style.map('Treeview', 
                  background=[('selected', COR_DESTAQUE)], # Azul Ciano
                  foreground=[('selected', 'black')])      # Letra preta para contraste

        # --- Configura o Cabeçalho (Títulos):
        style.configure("Treeview.Heading",
                        background="#1E1E1E",       # Cor do Cabeçalho (Mais escuro)
                        foreground="white",         # Cor do Texto do Cabeçalho
                        relief="flat",              # Remove o relevo 3D
                        font=ctk.CTkFont(weight="bold"))
        
        style.map("Treeview.Heading",
                  background=[('active', '#2B2B2B')])
        
        self.tabela_dados = ttk.Treeview(frame_tabela,
                                    columns=Coluna_tabela,
                                    show="headings")
        #--- Tabelas de Produtos --------------------------------------------------------

        self.tabela_dados.heading("ID_produto", text="SKU")
        self.tabela_dados.heading("Nome_produto", text="Nome do Produto")
        self.tabela_dados.heading("Categoria_produto", text="Categoria")
        self.tabela_dados.heading("Quantidade_produto", text="Quantidade")
        self.tabela_dados.heading("Preco_produto", text="Preço Unit.")
        self.tabela_dados.heading("Validade_produto", text="Data Val.")
    
        self.tabela_dados.column("ID_produto", width=5)
        self.tabela_dados.column("Nome_produto", width=100)
        self.tabela_dados.column("Categoria_produto", width=90)
        self.tabela_dados.column("Quantidade_produto", width=90)
        self.tabela_dados.column("Preco_produto", width=100)
        self.tabela_dados.column("Validade_produto", width=15)
        self.tabela_dados.pack(fill="both", expand=True)

        self.carregar_dados_json()

    #--- Excluir e Editar Produtos --------------------------------------------------------
        frame_exclusao_edicao = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_exclusao_edicao.pack(pady=3, side="top", fill="x")

        btn_excluir_produto = ctk.CTkButton(frame_exclusao_edicao, text="❌ Excluir ",
                                            text_color=COR_BRANCO, fg_color=COR_VERMELHO,
                                            font=self.FONTE_LETRAS,
                                            width=85,
                                            command=self.excluir_produto)
        btn_excluir_produto.pack(padx=6, side="right")

        
        btn_editar_produto = ctk.CTkButton(frame_exclusao_edicao, text="✏️ Editar ",
                                            text_color=COR_BRANCO, fg_color=COR_VERDE,
                                            font=self.FONTE_LETRAS,
                                            width=85,
                                            command=self.editar_produto)
        btn_editar_produto.pack(padx=6, side="right")

    #--- Cadastro de produtos ----------------------------------------------
    def funcao_cadastro(self): 
        tela_cadastro = index_cadastro.App()
        self.wait_window(tela_cadastro)

        self.carregar_dados_json()

    #--- Edição de produtos ----------------------------------------------
    def editar_produto(self):
    # 1. Verifica qual item está selecionado na tabela
        selecionado = self.tabela_dados.selection()
    
        selecionado = self.tabela_dados.selection()
        if not selecionado:
            return
    
        item_valores = self.tabela_dados.item(selecionado)['values']

        # Abre a tela passando os dados coletados
        tela_edicao = index_editar.App(parent=self, dados_produto=item_valores)
        self.wait_window(tela_edicao)

        self.after(200, self.carregar_dados_json)
        
        # 4. Atualiza a tabela principal após fechar a edição
        self.carregar_dados_json()
    
    #--- Exclusão de produtos --------------------------------------------
    def excluir_produto(self):
        item_selecionado = self.tabela_dados.selection()
        
        if not item_selecionado:
            messagebox.showwarning("Atenção", "Selecione um produto para excluir.")
            return

        valores = self.tabela_dados.item(item_selecionado, "values")
        id_remover = valores[0] # SKU
        nome = valores[1]

        if messagebox.askyesno("Excluir Completo", f"Tem certeza que deseja apagar '{nome}' e TODO o histórico dele?"):
            try:
                # 1. REMOVER DO CADASTRO (bd_produtos)
                if os.path.exists(bd_produtos):
                    with open(bd_produtos, "r", encoding="utf-8") as f:
                        dados = json.load(f)
                    
                    # Filtra removendo o produto (Chave: sku_produto)
                    nova_lista = [p for p in dados if str(p.get("sku_produto")) != str(id_remover)]
                    
                    with open(bd_produtos, "w", encoding="utf-8") as f:
                        json.dump(nova_lista, f, indent=4, ensure_ascii=False)

                # 2. REMOVER DO HISTÓRICO (historico_movimentacao)
                if os.path.exists(historico_movimentacao):
                    try:
                        with open(historico_movimentacao, "r", encoding="utf-8") as f:
                            dados_hist = json.load(f)
                        
                        # Filtra removendo o histórico (Chave: sku)
                        novo_hist = [h for h in dados_hist if str(h.get("sku")) != str(id_remover)]
                        
                        with open(historico_movimentacao, "w", encoding="utf-8") as f:
                            json.dump(novo_hist, f, indent=4, ensure_ascii=False)
                    except Exception:
                        pass # Se der erro no histórico (vazio), segue a vida

                # 3. ATUALIZAÇÃO VISUAL SEGURA
                self.tabela_dados.delete(item_selecionado)
                
                # --- A CORREÇÃO ESTÁ AQUI ---
                # Verifica se a tabela de histórico existe ANTES de tentar limpar
                if hasattr(self, 'tabela_movimentacao') and self.tabela_movimentacao.winfo_exists():
                    self.carregar_historico_na_tabela()

                messagebox.showinfo("Sucesso", "Produto e histórico apagados para sempre!")

            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao excluir: {e}")
                
    #--- Importar Dados do JSON pra Tabela ------------------------------
    def carregar_dados_json(self):
        # --- 1. Proteção de Interface (Mantido do seu código original) ---
        try:
            if not hasattr(self, 'tabela_dados') or not self.tabela_dados.winfo_exists():
                return
            for item in self.tabela_dados.get_children():
                self.tabela_dados.delete(item)
        except Exception:
            return

        if not os.path.exists(bd_produtos):
            return

        try:
            with open(bd_produtos, "r", encoding='utf-8') as arquivo:
                dados = json.load(arquivo)

            for produto in dados:
                sku_formatado = str(produto.get("sku_produto", "0")).strip().zfill(3)
                self.tabela_dados.insert("", "end", values=(
                    sku_formatado,
                    #str(produto.get("sku_produto", "N/A")), # str() evita erros se for número
                    str(produto.get("nome_produto", "N/A")), 
                    str(produto.get("categoria_produto", "N/A")),
                    str(produto.get("quantidade_produto", "0")),
                    str(produto.get("preco_produto", "N/A")),
                    str(produto.get("data_validade", "N/A")),
                ))

        except Exception as e:
            print(f"Erro ao ler JSON: {e}")


    #--- Função modulo de PESQUISA ---------------------------------------
    def pesquisar_produto(self, event=None):
        termo_digitado = self.caixa_pesquisa.get().lower().strip()
    
        for item in self.tabela_dados.get_children():
            self.tabela_dados.delete(item)

        # CORREÇÃO: Usar bd_produtos diretamente
        if not os.path.exists(bd_produtos):
            return 
    
        try:
            with open(bd_produtos, "r", encoding="utf-8") as f:
                lista_completa = json.load(f)

            for produto in lista_completa:
                sku_formatado = str(produto.get("sku_produto", "0")).strip().zfill(3)
                nome_original = str(produto.get("nome_produto", ""))
                
                if (termo_digitado in sku_formatado.lower()) or (termo_digitado in nome_original.lower()):
                    
                    self.tabela_dados.insert("", "end", values=(sku_formatado, 
                        nome_original, 
                        str(produto.get("categoria_produto", "")), 
                        str(produto.get("quantidade_produto", "0")), 
                        str(produto.get("preco_produto", "0.00")), 
                        str(produto.get("data_validade", ""))
                    ))
            
        except Exception as e:
            print(f"Erro ao filtrar: {e}")

#-------------------------------------------- FUNÇÃO DE TELA DE MOVIMENTAÇÕES -------------------------------------- 
    def funcao_movimentacoes(self):
        frame_inicial = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_inicial.pack(padx=110, pady=2, side="top", fill="x")
        
        titulo_inicia = ctk.CTkLabel(frame_inicial, 
                                     text="PAINEL DE \nMOVIMENTAÇÕES 🔁 \n" \
                                     "-----------------------------------------", 
                                     font=self.FONTE_TITULO, 
                                     text_color=COR_BRANCO) 
        titulo_inicia.pack(pady=2)

        frema_mostrar_nome_produto = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frema_mostrar_nome_produto.pack(padx=100, pady=5, side="top", fill="x")

        self.descricao_nome_produto = ctk.CTkLabel(frema_mostrar_nome_produto,
                                                   text="Nome do Produto:")
        self.descricao_nome_produto.pack(pady=5)

        self.lbl_produto_info = ctk.CTkLabel(frema_mostrar_nome_produto, 
                                             textvariable=self.var_nome_atual,
                                             font=ctk.CTkFont(size=20, weight="bold"),
                                             text_color=COR_BRANCO,
                                             width=280)
        self.lbl_produto_info.pack(pady=5)

        frame_acoes = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_acoes.pack(padx=80, pady=8, side="top", fill="x")

        self.caixa_sku = ctk.CTkEntry(frame_acoes,
                                      placeholder_text="Digite o SKU (ex: 0001)",
                                      width=150, height=35)
        self.caixa_sku.pack(side="left", padx=5)

        btn_Buscar = ctk.CTkButton(frame_acoes, text="🔍", width=50, height=35,
                                   fg_color=COR_CINZA, text_color=COR_DESTAQUE, 
                                   font=self.FONTE_LETRAS,
                                   command=self.buscar_produto_catalogo)
        btn_Buscar.pack(side="left", padx=5)

        self.caixa_qtd = ctk.CTkEntry(frame_acoes,
                                      placeholder_text="Qtd.",
                                      width=80, height=35)
        self.caixa_qtd.pack(side="left", padx=5)

        btn_entrada = ctk.CTkButton(frame_acoes, text=" Entrada ", width=100, height=35,
                                   fg_color=COR_CINZA, text_color=COR_DESTAQUE,
                                   font=self.FONTE_LETRAS,
                                   command=lambda: self.registrar_acao("Entrada"))
        btn_entrada.pack(side="left", padx=10)

        btn_saida = ctk.CTkButton(frame_acoes, text=" Saída ", width=100, height=35,
                                   fg_color=COR_CINZA, text_color="#FF5555",
                                   font=self.FONTE_LETRAS,
                                   command=lambda: self.registrar_acao("Saída"))
        btn_saida.pack(side="left", padx=10)

        frame_tabela = ctk.CTkFrame(self.main_frame, fg_color="transparent")
        frame_tabela.pack(padx=20, pady=20, fill="both", expand=True)

        colunas = ("Tipo", "Data", "Qtd", "SKU", "Nome", "Validade")
        
        style = ttk.Style()
        style.theme_use("default")
        style.configure("Treeview", background="#242424", 
                        fieldbackground="#242424", foreground="white", 
                        rowheight=30, borderwidth=0)
        style.map('Treeview', background=[('selected', COR_DESTAQUE)], 
                  foreground=[('selected', 'black')])
        style.configure("Treeview.Heading", background="#1E1E1E", 
                        foreground="white", relief="flat", 
                        font=ctk.CTkFont(weight="bold"))
        style.map("Treeview.Heading", background=[('active', '#2B2B2B')])

        self.tabela_movimentacao = ttk.Treeview(frame_tabela, columns=colunas, show="headings")
        
        self.tabela_movimentacao.heading("Tipo", text="Tipo")
        self.tabela_movimentacao.heading("Data", text="Data/Hora")
        self.tabela_movimentacao.heading("Qtd", text="Qtd")
        self.tabela_movimentacao.heading("SKU", text="SKU")
        self.tabela_movimentacao.heading("Nome", text="Produto")
        self.tabela_movimentacao.heading("Validade", text="Validade")

        self.tabela_movimentacao.column("Tipo", width=80, anchor="center")
        self.tabela_movimentacao.column("Data", width=120, anchor="center")
        self.tabela_movimentacao.column("Qtd", width=50, anchor="center")
        self.tabela_movimentacao.column("SKU", width=60, anchor="center")
        self.tabela_movimentacao.column("Nome", width=200)
        self.tabela_movimentacao.column("Validade", width=90, anchor="center")

        self.tabela_movimentacao.pack(fill="both", expand=True)

        self.carregar_historico_na_tabela()

    def buscar_produto_catalogo(self):
        self.var_nome_atual.set("")
        self.var_validade_atual.set("")
        
        sku_digitado = self.caixa_sku.get().strip()
        
        if not os.path.exists(bd_produtos):
            print(f"Erro: Arquivo {bd_produtos} não encontrado.")
            return

        try:
            with open(bd_produtos, "r", encoding="utf-8") as f:
                lista_produtos = json.load(f)            
            produto_encontrado = None

            if isinstance(lista_produtos, list):
                for item in lista_produtos:
                    if item.get("sku_produto") == sku_digitado:
                        produto_encontrado = item
                        break

            if produto_encontrado:
                self.var_sku_atual.set(sku_digitado)
                self.var_nome_atual.set(produto_encontrado.get('nome_produto', 'Sem Nome'))
                self.var_validade_atual.set(produto_encontrado.get('data_validade', 'N/A'))
                print(f"Sucesso: {produto_encontrado.get('nome_produto')} encontrado.")
            else:
                self.var_nome_atual.set("PRODUTO NÃO ENCONTRADO")
                print("Aviso: SKU não encontrado na lista de produtos.")

        except Exception as e:
            print(f"Erro ao ler o catálogo: {e}")

    def atualizar_estoque_principal(self, sku, qtd_movimentada, tipo_movimentacao):
        if not os.path.exists(bd_produtos):
            print("Erro: Arquivo não encontrado.")
            return
        try:
            with open(bd_produtos, "r", encoding="utf-8") as f:
                lista_produtos = json.load(f)

            produto_encontrado = False

            for produto in lista_produtos:
                if str(produto.get("sku_produto")) == str(sku):
                    
                    produto_encontrado = True
                    
                    qtd_atual = int(produto.get("quantidade_produto", 0))
                    qtd_alterar = int(qtd_movimentada)

                    if tipo_movimentacao == "Entrada":
                        nova_quantidade = qtd_atual + qtd_alterar
                    elif tipo_movimentacao == "Saída":
                        nova_quantidade = qtd_atual - qtd_alterar
                        if nova_quantidade < 0: nova_quantidade = 0

                    produto["quantidade_produto"] = str(nova_quantidade)
                    print(f"Estoque atualizado: De {qtd_atual} para {nova_quantidade}")
                    break 

            if produto_encontrado:
                with open(bd_produtos, "w", encoding="utf-8") as f:
                    json.dump(lista_produtos, f, indent=4, ensure_ascii=False)
            else:
                print("Erro: SKU não encontrado no JSON.")

        except Exception as e:
            print(f"Erro ao atualizar estoque: {e}")

    # --- Lógica de Gravar Entrada/Saída ---
    def registrar_acao(self, tipo):
        sku = self.var_sku_atual.get()
        nome = self.var_nome_atual.get()
        qtd = self.caixa_qtd.get()
        validade = self.var_validade_atual.get()

        if not sku or nome == "PRODUTO NÃO ENCONTRADO":
            print("Selecione um produto válido primeiro.")
            return
        if not qtd.isdigit():
            print("Digite uma quantidade válida (apenas números).")
            return
        
        self.atualizar_estoque_principal(sku, qtd, tipo)
 
        nova_movimentacao = {
            "tipo": tipo,
            "data": datetime.now().strftime("%d/%m/%Y %H:%M"),
            "sku": sku,
            "nome": nome,
            "quantidade": qtd,
            "validade": validade
        }

        historico = []
        if os.path.exists(historico_movimentacao):
            try:
                if os.stat(historico_movimentacao).st_size > 0:
                    with open(historico_movimentacao, "r", encoding="utf-8") as f:
                        historico = json.load(f)
            except Exception:
                historico = []

        historico.append(nova_movimentacao)
        
        with open(historico_movimentacao, "w", encoding="utf-8") as f:
            json.dump(historico, f, indent=4, ensure_ascii=False)
        
        print(f"{tipo} registrada e estoque atualizado!")

        self.caixa_qtd.delete(0, 'end')
        self.carregar_historico_na_tabela()
        
    # --- Lógica de Atualizar a Tabela Visual ---
    def carregar_historico_na_tabela(self):

        for item in self.tabela_movimentacao.get_children():
            self.tabela_movimentacao.delete(item)

        if not os.path.exists(historico_movimentacao):
            return

        try:
            with open(historico_movimentacao, "r", encoding="utf-8") as f:
                historico = json.load(f)

            for item in reversed(historico):
                self.tabela_movimentacao.insert("", "end", values=(
                    item["tipo"],
                    item["data"],
                    item["quantidade"],
                    item["sku"],
                    item["nome"],
                    item["validade"]
                ))
        except Exception as e:
            print(f"Erro ao atualizar tabela: {e}")    

#--------------------------------------------- FUNÇÃO DE TELA DE RELATÓRIOS -----------------------------------------
    def funcao_relatorios(self):
        titulo_inicia = ctk.CTkLabel(self.main_frame, 
                                     text="CONSULTA DE RELATÓTIOS 📉 ", 
                                     font=self.FONTE_TITULO, 
                                     text_color=COR_BRANCO) 
        titulo_inicia.pack(pady=50)

#------------------------------------------- FUNÇÃO DE TELA DE CONFIGURAÇÕES ----------------------------------------
    def funcao_configuracoes(self):
        '''self.dashboard()'''
        return

#--------------------------------------------------------------------------------------------------------------------
if __name__ == "__main__":
    app = App()
    app.mainloop()