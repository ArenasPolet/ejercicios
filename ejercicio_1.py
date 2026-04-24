import pandas as pd
import numpy as np

def validar_rut(r):
    r = str(r).upper().replace(".", "").replace("-", "")
    if len(r) < 2 or not r[:-1].isdigit(): return False
    
    # Cálculo en una sola línea usando suma de generadores
    dv_calc = 11 - (sum(int(d) * f for d, f in zip(r[:-1][::-1], [2, 3, 4, 5, 6, 7] * 2)) % 11)
    
    # Uso de get() en un diccionario para resolver el 10 y 11 mágicamente
    return r[-1] == {'11': '0', '10': 'K'}.get(str(dv_calc), str(dv_calc))



def procesar_auditoria(in_csv, out_csv):
    df = pd.read_csv(in_csv)
    # Asignación múltiple para las fechas
    emision, entrega = pd.to_datetime(df['fecha_emision']), pd.to_datetime(df['fecha_entrega'])
    
    # Concatenación directa de arreglos de NumPy
    df['observaciones'] = (
        np.where(entrega < emision, "Fecha error | ", "") +
        np.where(df['monto'] < 0, "Monto error | ", "") +
        np.where(~df['rut_proveedor'].apply(validar_rut), "RUT error | ", "")
    )
    
    df['observaciones'] = df['observaciones'].str.rstrip(" | ").replace("", "OK")
    df.to_csv(out_csv, index=False)

    # ---  SECCIÓN: REPORTE EN CONSOLA ---
    print("\n" + "="*60)
    print(" REPORTE DE AUDITORÍA DE ÓRDENES DE COMPRA")
    print("="*60)

    # Imprime la tabla sin el índice numérico para que se vea más limpia
    print(df.to_string(index=False))
    
    # Calculamos cuántas filas tienen errores
    total_errores = len(df[df['observaciones'] != 'OK'])
    
    print("-" * 60)
    if total_errores == 0:
        print("✅ Auditoría impecable: No se detectaron anomalías.")
    else:
        print(f" ALERTA: Se detectaron {total_errores} orden(es) con anomalías.")
    print("="*60 + "\n")

    

if __name__ == "__main__":
    procesar_auditoria("ordenes_compra.csv", "auditoria_resultados.csv")