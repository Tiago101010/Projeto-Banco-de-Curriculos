import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    
    #=====================================FUNÇÕES EXECUTIVAS
    # apagador() oculta os frames na troca de páginas.
    def apagador(self):
        self.frame1.place_forget()
        self.frame2.place_forget()
        self.frame3.place_forget()
        self.frame4.place_forget()
        self.frame5.place_forget()
    #=====================================FUNÇÕES DE COMANDO
    # menu() mostra 4 botões de sendo eles: registrar, consultar, alterar e sair. 
    def menu(self):
        self.frame5.place(x=0,y=0)
        self.apagador()
        self.frame2.place(x=0, y=0)

        label1 = ctk.CTkLabel(self.frame2, text="Banco de Currículos ")
        label1.place(x=110, y=60)

        button1 = ctk.CTkButton(self.frame2, text="registrar", command=self.registrar)
        button2 = ctk.CTkButton(self.frame2, text="consulta", command=self.consultar)
        button3 = ctk.CTkButton(self.frame2, text="alterar", command=self.alterar)
        button4 = ctk.CTkButton(self.frame2, text="sair", command=self.destroy)

        button1.place(x=110, y=110)
        button2.place(x=110, y=160)
        button3.place(x=110, y=210)
        button4.place(x=110, y=260)


    # registrar() é onde coletamos os dados do candidato, sendo eles: nome,idade,e-mmail, telefone,
    # opções de  vale transporte,clt e pj, vaga pretendida e o currículo em pdf.
    def registrar(self):
        self.frame5.place(x=0,y=0)
        self.apagador()
        #mostra na tela o frame menu
        self.frame1.place(x=0, y=0)
        # variavel de correção das posições frame cartesinas
        x = 60
        y = 60
        # estruturas interativas e visuais
        self.label1 = ctk.CTkLabel(self.frame1, text="nome:")
        self.label2 = ctk.CTkLabel(self.frame1, text="idade:")
        self.label3 = ctk.CTkLabel(self.frame1, text="e-mail:")
        self.label4 = ctk.CTkLabel(self.frame1, text="telefone:")
        self.label5 = ctk.CTkLabel(self.frame1, text="vaga")
        self.label6 = ctk.CTkLabel(self.frame1, text="curriculo")
        self.label7 = ctk.CTkLabel(self.frame1, text="Dados de contato")
        self.label8 = ctk.CTkLabel(self.frame1, text="Dados para vaga")
        self.label1.place(x=10, y=10+y)
        self.label2.place(x=10, y=60+y)
        self.label3.place(x=10, y=110+y)
        self.label4.place(x=10, y=160+y)
        self.label5.place(x=310, y=110+y)
        self.label6.place(x=310, y=160+y)
        self.label7.place(x=10, y=10)
        self.label8.place(x=310, y=10)

        self.entry1 = ctk.CTkEntry(self.frame1)
        self.entry2 = ctk.CTkEntry(self.frame1)
        self.entry3 = ctk.CTkEntry(self.frame1)
        self.entry4 = ctk.CTkEntry(self.frame1)
        self.entry1.place(x=110, y=10+y)
        self.entry2.place(x=110, y=60+y)
        self.entry3.place(x=110, y=110+y)
        self.entry4.place(x=110, y=160+y)

        self.checkbutton1 = ctk.CTkCheckBox(self.frame1, text="VT")
        self.checkbutton2 = ctk.CTkCheckBox(self.frame1, text="CLT")
        self.checkbutton3 = ctk.CTkCheckBox(self.frame1, text="PJ")
        self.checkbutton1.place(x=310, y=10+y)
        self.checkbutton2.place(x=310, y=60+y)
        self.checkbutton3.place(x=400, y=60+y)

        self.combobox1 = ctk.CTkComboBox(self.frame1, values=["selcione um item"])
        self.combobox1.place( x=400,y=110+y)
        
        self.button1 = ctk.CTkButton(self.frame1, text="Salvar")
        self.button2 = ctk.CTkButton(self.frame1, text="voltar", command=self.menu)
        self.button3 = ctk.CTkButton(self.frame1, text="upload")
        self.button1.place(x=400, y=360+y)
        self.button2.place(x=10, y=360+y)
        self.button3.place(x=400, y=160+y)
    def consultar(self):
        self.frame3.place(x=0,y=0)
        # mostra os dados registrados do candidato
        y=100
        yy =60
        self.label11 = ctk.CTkLabel(self.frame3, text=f"nome: {y}")
        self.label22 = ctk.CTkLabel(self.frame3, text=f"idade: {y}")
        self.label33 = ctk.CTkLabel(self.frame3, text=f"e-mail: {y}")
        self.label44 = ctk.CTkLabel(self.frame3, text=f"telefone: {y}")
        self.label55 = ctk.CTkLabel(self.frame3, text=f"vaga: {y}")
        self.label66 = ctk.CTkLabel(self.frame3, text="curriculo")
        self.label77 = ctk.CTkLabel(self.frame3, text="Pesquisar")
        self.label88 = ctk.CTkLabel(self.frame3, text=f"VT: {y}")
        self.label99 = ctk.CTkLabel(self.frame3, text=f"CLT: {y}")
        self.label1010 = ctk.CTkLabel(self.frame3, text=f"PJ: {y}")
        self.label11.place(x=10, y=10+yy)
        self.label22.place(x=10, y=60+yy)
        self.label33.place(x=10, y=110+yy)
        self.label44.place(x=10, y=160+yy)
        self.label55.place(x=310, y=110+yy)
        self.label66.place(x=310, y=160+yy)
        self.label77.place(x=10, y=10)
        self.label88.place(x=310, y=10+yy)
        self.label99.place(x=310, y=60+yy)
        self.label1010.place(x=400, y=60+yy)

        entry_pesquisar = ctk.CTkEntry(self.frame3)
        entry_pesquisar.place(x = 110,y = 10)

        button_pesquisar = ctk.CTkButton(self.frame3, text="ok")
        button_pesquisar.place( x= 260,y =10)
        # mostra o PDF
        button33 = ctk.CTkButton(self.frame3, text="view")
        button2 = ctk.CTkButton(self.frame3, text="voltar", command=self.menu)
        button33.place(x=400, y=160+yy)
        button2.place(x=10, y=550)
    def alterar(self):
        self.apagador()
        #mostra na tela o frame menu
        self.frame4.place(x=0, y=0)
        # variavel de correção das posições frame cartesinas
        x = 60
        y = 300
        # estruturas interativas e visuais
        self.label1 = ctk.CTkLabel(self.frame4, text="nome:")
        self.label2 = ctk.CTkLabel(self.frame4, text="idade:")
        self.label3 = ctk.CTkLabel(self.frame4, text="e-mail:")
        self.label4 = ctk.CTkLabel(self.frame4, text="telefone:")
        self.label5 = ctk.CTkLabel(self.frame4, text="vaga")
        self.label6 = ctk.CTkLabel(self.frame4, text="curriculo")
        self.label7 = ctk.CTkLabel(self.frame4, text="Dados de contato")
        self.label8 = ctk.CTkLabel(self.frame4, text="Dados para vaga")
        self.label1.place(x=10, y=10+y)
        self.label2.place(x=10, y=60+y)
        self.label3.place(x=10, y=110+y)
        self.label4.place(x=10, y=160+y)
        self.label5.place(x=310, y=110+y)
        self.label6.place(x=310, y=160+y)
        self.label7.place(x=10, y=y-20)
        self.label8.place(x=310, y=y-20)

        self.entry1 = ctk.CTkEntry(self.frame4)
        self.entry2 = ctk.CTkEntry(self.frame4)
        self.entry3 = ctk.CTkEntry(self.frame4)
        self.entry4 = ctk.CTkEntry(self.frame4)
        self.entry1.place(x=110, y=10+y)
        self.entry2.place(x=110, y=60+y)
        self.entry3.place(x=110, y=110+y)
        self.entry4.place(x=110, y=160+y)

        self.checkbutton1 = ctk.CTkCheckBox(self.frame4, text="VT")
        self.checkbutton2 = ctk.CTkCheckBox(self.frame4, text="CLT")
        self.checkbutton3 = ctk.CTkCheckBox(self.frame4, text="PJ")
        self.checkbutton1.place(x=310, y=10+y)
        self.checkbutton2.place(x=310, y=60+y)
        self.checkbutton3.place(x=400, y=60+y)

        self.combobox1 = ctk.CTkComboBox(self.frame4, values=["selcione um item"])
        self.combobox1.place( x=400,y=110+y)
        #
        self.button1 = ctk.CTkButton(self.frame4, text="Salvar")
        self.button2 = ctk.CTkButton(self.frame4, text="voltar", command=self.menu)
        self.button3 = ctk.CTkButton(self.frame4, text="upload")
        self.button1.place(x=400, y=550)
        self.button2.place(x=10, y=550)
        self.button3.place(x=400, y=460)
        #label de divisão
        label_divisao = ctk.CTkLabel(self.frame4, text="_"*96)
        label_divisao.place( x=10, y= 250)
        # mostra os dados registrados do candidato
        yy =60
        self.label11 = ctk.CTkLabel(self.frame4, text=f"nome: {y}")
        self.label22 = ctk.CTkLabel(self.frame4, text=f"idade: {y}")
        self.label33 = ctk.CTkLabel(self.frame4, text=f"e-mail: {y}")
        self.label44 = ctk.CTkLabel(self.frame4, text=f"telefone: {y}")
        self.label55 = ctk.CTkLabel(self.frame4, text=f"vaga: {y}")
        self.label66 = ctk.CTkLabel(self.frame4, text="curriculo")
        self.label77 = ctk.CTkLabel(self.frame4, text="Pesquisar")
        self.label88 = ctk.CTkLabel(self.frame4, text=f"VT: {y}")
        self.label99 = ctk.CTkLabel(self.frame4, text=f"CLT: {y}")
        self.label1010 = ctk.CTkLabel(self.frame4, text=f"PJ: {y}")
        self.label11.place(x=10, y=10+yy)
        self.label22.place(x=10, y=60+yy)
        self.label33.place(x=10, y=110+yy)
        self.label44.place(x=10, y=160+yy)
        self.label55.place(x=310, y=110+yy)
        self.label66.place(x=310, y=160+yy)
        self.label77.place(x=10, y=10)
        self.label88.place(x=310, y=10+yy)
        self.label99.place(x=310, y=60+yy)
        self.label1010.place(x=400, y=60+yy)

        entry_pesquisar = ctk.CTkEntry(self.frame4)
        entry_pesquisar.place(x = 110,y = 10)

        button_pesquisar = ctk.CTkButton(self.frame4, text="ok")
        button_pesquisar.place( x= 260,y =10)
        # mostra o PDF
        self.button33 = ctk.CTkButton(self.frame4, text="view")
        self.button33.place(x=400, y=160+yy)
    #=====================================FUNÇÕES DE SISTEMA
    def __init__(self):
        super().__init__()
        self.title("Banco de Currículos")
        self.geometry("600x600")
        # FRAMES
        x=600
        y=600
        self.frame1 = ctk.CTkFrame(self, width=x, height=y)
        self.frame2 = ctk.CTkFrame(self, width=x, height=y)
        self.frame3 = ctk.CTkFrame(self, width=x, height=y)
        self.frame4 = ctk.CTkFrame(self, width=x, height=y)
        self.frame5 = ctk.CTkFrame(self, width=x, height=y,fg_color="black")
        # Corrigido: agora chama o menu inicial
        self.menu()

if __name__ == "__main__":
    app = App()
    app.mainloop()
