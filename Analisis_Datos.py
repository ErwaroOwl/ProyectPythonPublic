import pandas as pd

#cargar archivo
df=pd.read_csv('Anexo_datos_horas.csv')

df.shape

#limpieza general
df.columns = df.columns.str.strip()
df['Departamento'] = df['Departamento'].str.replace('DiseÃ±o', 'Diseño',
regex=False)

#formato
df['Entrada_dt'] = pd.to_datetime(df['Fecha'] +' '+ df['Hora_Entrada'], dayfirst=True)
df['Salida_dt'] = pd.to_datetime(df['Fecha'] +' '+ df['Hora_Salida'], dayfirst=True)

diferencia = df['Salida_dt']-df['Entrada_dt']
df['Horas_Trabajadas'] = (diferencia.dt.total_seconds() /3600).round(2)
df['Horas_Extras'] = (df['Horas_Trabajadas']-8).clip(lower=0).round(2)



#print(df.describe())k

print(df[['ID_Empleado',
          'NombreCompleto',
           'Departamento',
         'Fecha',
         'Hora_Entrada',
         'Hora_Salida', 
         'Horas_Trabajadas', 
         'Horas_Extras']])
