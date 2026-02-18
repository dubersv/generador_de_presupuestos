from fpdf import FPDF

proyecto = input("ingrese la descripcion del proyecto: ")
horas_estimadas = input("ingrese el total de las horas estimadas: ")
valor_hora = input("introduzca el valor de la hora trabajada: ")
plazo_estimado = input("introduzca el tiempo estimado de finalizacion: ")

valor_total = int(horas_estimadas)* int(valor_hora)

pdf= FPDF()

pdf.add_page()


pdf.image("template.png", x=0 , y=0 , w=210)


pdf.set_font("Arial", size= 12)

pdf.text(115,145, proyecto)
pdf.text(115,160, horas_estimadas)
pdf.text(115,175, valor_hora)
pdf.text(115,190, plazo_estimado)
pdf.text(114, 205, str(valor_total))


pdf.output("Factura.pdf")








