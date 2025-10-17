from datetime import datetime
hoy = datetime.today()
try:
    year=int(input("dame tu fecha de nacimiento: "))
    if year < 0:
        raise Exception("El año no puede ser menor a 0")
    if year > hoy.year:
        raise Exception("No puedes poner una fecha del futuro")
    years = hoy.year - year
    print(f"naciste hace {years} años")
except Exception as e:
    print(e)
