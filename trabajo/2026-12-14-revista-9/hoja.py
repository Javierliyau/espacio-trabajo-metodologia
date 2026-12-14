from PIL import Image
fs='08a-tipos 08b-palabras 12a-boton 12b-tabla4 14a-red 14b-mnc 15a-limites 15b-cuotas'.split()
s=Image.new('RGB',(1536,4*340),'white')
for i,f in enumerate(fs):
    s.paste(Image.open('sitio/%s.jpg'%f).resize((764,335)),((i%2)*770,(i//2)*340))
s.save('hoja.png')
