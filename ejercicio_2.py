import pandas as pd
import numpy as np

def procesar_dictamenes(textos):
    # 1. Convertimos la lista base en un DataFrame de inmediato
    df = pd.DataFrame({"texto": textos})
    
    # 2. EXTRACCIÓN DEL CÓDIGO (Regex)
    # Buscamos "N° " seguido de espacios opcionales (\s*) y capturamos números, puntos y guiones ([\d\.-]+)
    df['codigo'] = df['texto'].str.extract(r'N°\s*([\d\.-]+)')
    
    # 3. EXTRACCIÓN DE LA INSTITUCIÓN (Regex)
    # Capturamos "Municipalidad de..." o "Ministerio de..." hasta que se encuentre un punto o una coma ([^\.,]+)
    patron_institucion = r'(Municipalidad de [^\.,]+|Ministerio de [^\.,]+)'
    df['institucion'] = df['texto'].str.extract(patron_institucion)
    
    # 4. DETERMINACIÓN DEL ESTADO (Búsqueda Vectorizada)
    # np.select es la forma más limpia de hacer múltiples "if/else" en Pandas
    condiciones = [
        df['texto'].str.contains(r'(?i)aprueba'),  # (?i) ignora mayúsculas/minúsculas
        df['texto'].str.contains(r'(?i)rechaza')
    ]
    elecciones = ['Aprobado', 'Rechazado']
    
    # Si no cumple ninguna condición, queda "Pendiente"
    df['estado'] = np.select(condiciones, elecciones, default='Pendiente')
    
    # Retornamos el DataFrame limpio, ordenando y filtrando solo las columnas útiles
    return df[['codigo', 'institucion', 'estado']]

if __name__ == "__main__":
    # Textos de prueba simulando ingresos crudos
    textos_legales = [
        "Dictamen N° 15.234-2023: Tras revisar los antecedentes, se aprueba la solicitud de la Municipalidad de Santiago respecto a los viáticos.",
        "Resolución N° 9.876-2022: Se rechaza el recurso de protección interpuesto por el Ministerio de Salud, ya que no procede según la ley.",
        "Dictamen N° 456-2024: Se solicita mayor información contable a la Municipalidad de Valparaíso. El proceso queda pendiente de revisión.",
        "Oficio N° 88.123-2023: Conforme a la normativa, se aprueba el presupuesto de infraestructura asignado al Ministerio de Educación."
    ]
    
    # Ejecutamos la función
    df_resultados = procesar_dictamenes(textos_legales)
    
    # Imprimimos el reporte en consola
    print("\n" + "="*75)
    print("🏛️  REPORTE DE EXTRACCIÓN DE DICTÁMENES (NLP/REGEX)")
    print("="*75)
    print(df_resultados.to_string(index=False))
    print("="*75 + "\n")