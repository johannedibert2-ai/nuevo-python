import os 

bg = "#644646"

def validar_fondo_negro(valor_bg):
    """Devuelve True si el valor representa negro (hex #000/#000000, 'black' o rgb(0,0,0))."""
    if not isinstance(valor_bg, str):
        return False
    v = valor_bg.strip().lower()
    if v in ("#000", "#000000", "black"):
        return True
    if v.startswith("rgb"):
        nums = [int(n) for n in ''.join(ch if (ch.isdigit() or ch==',') else ' ' for ch in v).split() if n.isdigit()]
        if len(nums) >= 3 and nums[0] == 0 and nums[1] == 0 and nums[2] == 0:
            return True
    return False

def crear_proyecto(nombre_proyecto, fondo=None):
    if fondo is None:
        fondo = bg
    if validar_fondo_negro(fondo):
        print("Fondo validado: negro.")
    else:
        print(f"Fondo no es negro: {fondo}")
    if not os.path.exists(nombre_proyecto):
        os.makedirs(nombre_proyecto)
        print(f"proyecto '{nombre_proyecto}' creado existosamente.")
    else:
        print(f'el proyecto \"{nombre_proyecto}\" ya existe. ')
        raise FileNotFoundError(f"El proyecto '{nombre_proyecto}' ya existe.")
