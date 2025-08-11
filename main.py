import tkinter as tk 
from tkinter import messagebox

def calcularIMC():
    peso=float(txtPeso.get())
    
    altura= float(txtAltura.get())
    
    imc= peso/(altura*altura)
    messagebox.showinfo(
        title="Su IMC",
        message=f"Su IMC es de: {imc}"
    )
    if imc< 18.5:
        lblEstado.config(text="Estado: El peso es bajo")
    elif imc>=18.5 and imc<=24.9:
        lblEstado.config(text="Estado: El peso es un peso normal")
    elif imc>=25 and imc<=29.9:
        lblEstado.config(text="Estado: El estado es de sobrepeso")
    elif imc>=30 and imc<=34.9:
        lblEstado.config(text="Estado: El estado es de Obesidad tipo 1")
    elif imc>=35 and imc<=39.9:
        lblEstado.config(text="Estado: El estado es de Obesidad tipo 2")
    else:
        lblEstado.config(text="Estado: El estado es de Obesidad tipo 3")

frmCalcular=tk.Tk()
frmCalcular.title("Sistema para calculo de IMC")
frmCalcular.attributes("-alpha", 0.90)

#Definir la cuadricula
#En este caso: columnas:3,filas:5
frmCalcular.rowconfigure(0, weight=1)
frmCalcular.rowconfigure(1,weight=1)
frmCalcular.rowconfigure(2,weight=1)
frmCalcular.rowconfigure(3,weight=1)
frmCalcular.rowconfigure(4,weight=1)

frmCalcular.columnconfigure(0,weight=3)
frmCalcular.columnconfigure(1,weight=3)
frmCalcular.columnconfigure(2,weight=3)


lbltitulo= tk.Label(
    frmCalcular,
    text=("Calculo del índice de masa corporal"),
    font=("Arial", 26, "bold")
)

#grid se usa para acomodar las cosas de manera cuadriculada, row es la fila, se empieza con 0 por el lenguaje computacional, despues de definir el texto 
#y el primer grid se tiene que crear un txt para guardar los datos que el usuario esta insertado

lbltitulo.grid(
    row=0, column=0, columnspan=3
)

lblPeso=tk.Label(frmCalcular,text=("Peso: "))
lblPeso.grid(row=1,column=0)
txtPeso=tk.Entry(frmCalcular)
txtPeso.grid(row=1,column=1,columnspan=2)


lblaltura=tk.Label(frmCalcular,text="Altura: ")
lblaltura.grid(row=2,column=0)
txtAltura=tk.Entry(frmCalcular)
txtAltura.grid(row=2,column=1,columnspan=2)

btnejecutar=tk.Button(frmCalcular, text="Calcular IMC",command=calcularIMC)
btnejecutar.grid(row=3, column=2)


lblEstado= tk.Label(frmCalcular,text="Estado: ")
lblEstado.grid(
    row=4,
    column=0,
    columnspan=3,
    padx=5,
    pady=5,
    sticky="W"
)

frmCalcular.mainloop()


