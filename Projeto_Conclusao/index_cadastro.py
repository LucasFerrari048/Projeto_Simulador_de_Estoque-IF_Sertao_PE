import customtkinter as ctk
import tkinter as tk
from tkinter import ttk
from tkinter import font
from CTkMessagebox import CTkMessagebox
import json
import os

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# --- Cores ----
COR_BRANCO = "#FFFFFF"
COR_PRETO = "#000000"
COR_VERMELHO = "#B90000"
COR_VERDE = "#00B11B"

class App(ctk.CTkToplevel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.attributes("-topmost", True)
        

#--- Tela de Login ----------------------------------------------
        self.title("Cadastro de Produtos")
        self.geometry("450x550")

        # --- Letras com cores personalizadas baseadas na sua imagem -------------------------------
        self.FONTE_TITULO = ctk.CTkFont(family="Helvetica", size=22, weight="bold", slant="italic")
        self.FONTE_LETRAS = ctk.CTkFont(family="Arial", size=17, weight="normal")
        self.FONTE_LETRAS_DOIS = ctk.CTkFont(family="Calibri", size=17, weight="bold")
        #-------------------------------------------------------------------------------------------

        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.main_frame = ctk.CTkFrame(self)
        self.main_frame.grid(row=0, column=0, sticky="nsew")

        titulo_inicia = ctk.CTkLabel(self.main_frame, text="Cadastro de Produtos", 
                                     text_color=COR_BRANCO,
                                     font=self.FONTE_TITULO)
        titulo_inicia.pack(padx=20, pady=24)        

        frame_cadastro = ctk.CTkFrame(self.main_frame)
        frame_cadastro.pack(padx=30, pady=10, fill="x")

        text_nome_produto = ctk.CTkLabel(frame_cadastro, 
                                          text="Digite o Nome do Produto:",
                                          font=self.FONTE_LETRAS)
        text_nome_produto.pack(padx=8, pady=(10, 0), anchor="w")
        self.caixa_text_nome_produto = ctk.CTkEntry(frame_cadastro,
                                          placeholder_text="     Digite Aqui 📦​ ",
                                          width=450,
                                          height=30,
                                          font=self.FONTE_LETRAS_DOIS)
        self.caixa_text_nome_produto.pack(padx=8, pady=(3, 10), anchor="w")

        text_sku_produo= ctk.CTkLabel(frame_cadastro,
                                     text="Digite o SKU:",
                                     font=self.FONTE_LETRAS)
        text_sku_produo.pack(padx=8,pady=(10, 0), anchor="w")
        self.caixa_text_sku_produto = ctk.CTkEntry(frame_cadastro,
                                          placeholder_text="     Digite Aqui 🆔​ ",
                                          width=450,
                                          height=30,
                                          font=self.FONTE_LETRAS_DOIS)
        self.caixa_text_sku_produto.pack(padx=8, pady=(3, 10), anchor="w")
        
        text_categoria_produo= ctk.CTkLabel(frame_cadastro,
                                     text="Digite a Categoria:",
                                     font=self.FONTE_LETRAS)
        text_categoria_produo.pack(padx=8,pady=(10, 0), anchor="w")
        self.caixa_text_categoria_produto = ctk.CTkEntry(frame_cadastro,
                                          placeholder_text="     Digite Aqui 🗃️​ ",
                                          width=450,
                                          height=30,
                                          font=self.FONTE_LETRAS_DOIS)
        self.caixa_text_categoria_produto.pack(padx=8, pady=(3, 10), anchor="w")
        
        text_preco_produo= ctk.CTkLabel(frame_cadastro,
                                     text="Digite o Preço:",
                                     font=self.FONTE_LETRAS)
        text_preco_produo.pack(padx=8,pady=(10, 0), anchor="w")
        self.caixa_text_preco_produto = ctk.CTkEntry(frame_cadastro,
                                          placeholder_text="     Digite Aqui 💲​​ ",
                                          width=450,
                                          height=30,
                                          font=self.FONTE_LETRAS_DOIS)
        self.caixa_text_preco_produto.pack(padx=8, pady=(3, 10), anchor="w")

        text_DataValidade_produto = ctk.CTkLabel(frame_cadastro, 
                                                 text="Data de Validade (AAAA-MM-DD):",
                                                 font=self.FONTE_LETRAS)
        text_DataValidade_produto.pack(padx=8, pady=(10, 0), anchor="w")

        self.caixa_text_DataValidade_produto = ctk.CTkEntry(frame_cadastro, 
                          placeholder_text="Ano-Mês-Dia",
                          width=120,
                          font=self.FONTE_LETRAS_DOIS)
        self.caixa_text_DataValidade_produto.pack(padx=8, pady=(8, 10), anchor="w")

        btn_salvar = ctk.CTkButton(frame_cadastro, 
                                   text="  Salvar ✔️",
                                   width=20,
                                   font=("Arial", 18,"bold"),
                                   fg_color=COR_VERDE,
                                   command=self.backups_cadastro_JSON)
        btn_salvar.pack(side="right", padx=3, pady=3, anchor="e")

        btn_cancelar = ctk.CTkButton(frame_cadastro, 
                                     text=" Cancelar ❌",
                                     width=20,
                                     font=("Arial", 18,"bold"),
                                     fg_color=COR_VERMELHO,
                                     command=self.destroy)
        btn_cancelar.pack(side="right", padx=3, pady=3, anchor="e")

    def backups_cadastro_JSON(self):
        
        # 1. Captura e formata o SKU imediatamente
        sku_cru = self.caixa_text_sku_produto.get().strip()
        sku_formatado = sku_cru.zfill(3) if sku_cru.isdigit() else sku_cru
        
        biblioteca_backups = {
            'nome_produto': self.caixa_text_nome_produto.get(),
            'sku_produto': str(self.caixa_text_sku_produto.get()).strip().zfill(3),
            'categoria_produto': self.caixa_text_categoria_produto.get(),
            'preco_produto': self.caixa_text_preco_produto.get(),         
            'data_validade': self.caixa_text_DataValidade_produto.get()   
        }               
    
        pasta_do_script = os.path.dirname(os.path.abspath(__file__))

        caminho_completo_backups = os.path.join(pasta_do_script, "backup_produto.json")

 # --- LÓGICA DE ACUMULAÇÃO ---
    
        lista_produtos = []
        if os.path.exists(caminho_completo_backups):
            try:
                with open(caminho_completo_backups, "r", encoding='utf-8') as arquivo:
                    conteudo = json.load(arquivo)
                
                    if isinstance(conteudo, list):
                        lista_produtos = conteudo
                    else:
                        lista_produtos = [conteudo]
                    
            except json.JSONDecodeError:
                lista_produtos = []

        lista_produtos.append(biblioteca_backups)

        try:
            with open(caminho_completo_backups, "w", encoding='utf-8') as arquivo:
                json.dump(lista_produtos, arquivo, indent=4, ensure_ascii=False)
        
            mensagem_confirma = CTkMessagebox(title="Sucesso", 
                                message=" Produto Salvo \n Com Sucesso ✔️ ",
                                icon="info",
                                option_1="Ok")
                
            if mensagem_confirma.get()== "Ok":
                self.destroy()
                        
        except Exception as e:
            CTkMessagebox(title="Erro", 
                                message=f"❌ Erro ao salvar: {e}",
                                icon="cancel")

if __name__ == "__main__":
    app = App()
    app.mainloop() 