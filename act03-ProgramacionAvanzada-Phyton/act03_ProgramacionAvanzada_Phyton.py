from ast import Or
import tkinter as tk
from tkinter import messagebox
from webbrowser import get

def calcular_temps():

     if tbcelsius.get() or tbFahrenheit.get() or tbKelvin.get():
        try:
            if tbcelsius.get():
                
                c = float(tbcelsius.get())
                f = (c * 9/5) + 32
                kel = c + 273.15
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(kel, 2)))
                tbFahrenheit.delete(0, tk.END)
                tbFahrenheit.insert(0, str(round(f, 2)))


            elif tbFahrenheit.get():
                f = float(tbFahrenheit.get())
                c = (f - 32) * 5/9
                kel = c + 273.15
                tbcelsius.delete(0, tk.END)
                tbcelsius.insert(0, str(round(c, 2)))
                tbKelvin.delete(0, tk.END)
                tbKelvin.insert(0, str(round(kel, 2)))

            elif tbKelvin.get():
                kel = float(tbKelvin.get())
                c = kel - 273.15
                f = (c * 9/5) + 32
                tbcelsius.delete(0, tk.END)
                tbcelsius.insert(0, str(round(c, 2)))
                tbFahrenheit.delete(0, tk.END)
                tbFahrenheit.insert(0, str(round(f, 2)))

        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores validos para el calculo.")
     else:
          messagebox.showwarning("Advertencia","ingrese valores para el calculo de temperatura.")

    
def limpiar():
    tbcelsius.delete(0,tk.END)
    tbFahrenheit.delete(0,tk.END)
    tbKelvin.delete(0,tk.END)
    messagebox.showinfo(message="Limpiando...",title="presiona boton de limpiar")
    
#crear ventana principal
ventana= tk.Tk()
ventana.title("conversor de temperaturas ")

# Etiquetas 
#tk.label(ventana, text= "Celsius").grid(row=0, column=0, padx=10, pady=10) 
lblcelsius=tk.Label(ventana,text="celsius")
lblcelsius.grid(row=0,column=0,padx=10,pady=10)
#tk.Label(ventana, text="Fahrenheit").grid(row=1, column=1, padx=10, pady=10)
lblFahrenheit=tk.Label(ventana,text="Fahrenheit")
lblFahrenheit.grid(row=1,column=0,padx=10,pady=10)
#tk.jabel(ventana, text= "Kelvin).grid(row=0, column=0,padx=10,pady=10)
lblKelvin=tk.Label(ventana,text="Kelvin")
lblKelvin.grid(row=2,column=0,padx=10,pady=10)

#entradadas
tbcelsius=tk.Entry(ventana)
tbFahrenheit=tk.Entry(ventana)
tbKelvin=tk.Entry(ventana)

tbcelsius.grid(row=0,column=1,padx=10,pady=10)
tbFahrenheit.grid(row=1,column=1,padx=10,pady=10)
tbKelvin.grid(row=2,column=1,padx=10,pady=10)

#botones
btnCalcular=tk.Button(ventana,text="Calcular", command=calcular_temps)
btnLimpiar= tk.Button(ventana,text="Limpiar",command=limpiar)

btnCalcular.grid(row=3,column=0,padx=10,columnspan=2,pady=10)
btnLimpiar.grid(row=4,column=0,padx=10,columnspan=2,pady=10) 


#ejecucion de la ventana
ventana.mainloop()