#!/usr/bin/env python
# coding: utf-8

# <h2 align="center">Coffee Sales Analysis</h2>

# *Importamos librerías*

# In[1]:


import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency


# *Leemos dataset y determinamos su dimensión (número de filas y columnas)*

# In[2]:


df=pd.read_csv('index_1.csv')
print(df.shape) 


# In[3]:


#El dataset contiene 7 columnas y 196 filas


# *Mostramos primeras 5 filas del DataFrame*

# In[4]:


df.head() 


# *Resumen Estadístico*

# In[5]:


df.describe() 


# # Análisis

# - ¿Cuál es la venta total por tipo de café? ¿Cuál es el café más vendido y el menos vendido? 
# 
# - ¿Cuál es el precio promedio por tipo de café? 
# 
# - ¿Cuál es el número de ventas por tipo de pago (cash vs card)? 
# 
# - ¿Cuál es la venta más alta y más baja registrada, y a qué café corresponde? 
# 
# - ¿Cuál es la desviación estándar de los precios? ¿Hay cafés que se venden siempre a precios similares o muy variables? 
# 
# - ¿Qué porcentaje del total de ventas representa cada tipo de café? 
# 
# - ¿Existe alguna relación entre el tipo de café y el tipo de pago más usado? 
# 
# - Analizar si el café más barato tiene más ventas que el más caro. 
# 
# - ¿Qué café genera más ingresos totales a pesar de su precio individual?

# ### 1) ¿Cuál es la venta total por tipo de café? ¿Cuál es el café más vendido y el menos vendido?

# In[6]:


# Configuración de estilo

sns.set_style("whitegrid")

# Paleta personalizada con tonos marrones
brown_palette = ["#6F4E37", "#8B4513", "#A0522D", "#C68642", "#D2B48C"]

sns.set_palette(brown_palette)

# Configuración global de matplotlib
plt.rcParams["figure.figsize"] = (8,5)
plt.rcParams["axes.titlesize"] = 14
plt.rcParams["axes.labelsize"] = 12
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["font.family"] = "serif"

# Agrupar ventas por tipo de café

total_por_cafe = df.groupby('coffee_name')['money'].sum().sort_values(ascending=False)

# Convertir a DataFrame
total_por_cafe_df = total_por_cafe.reset_index()
total_por_cafe_df.columns = ['Coffee Name', 'Total Sales']


# Gráfico de barras horizontales

sns.barplot(
    data=total_por_cafe_df,
    x='Total Sales',
    y='Coffee Name',
    palette=brown_palette
)

plt.title("Venta Total por Tipo de Café")
plt.xlabel("Total de Ventas ($)")
plt.ylabel("Tipo de Café")

# Añadir valores al final de cada barra
for index, value in enumerate(total_por_cafe_df['Total Sales']):
    plt.text(value + 5, index, f"${value:,.0f}", va='center')

plt.tight_layout()
plt.show()

# Mostrar tabla
total_por_cafe_df


# El café que más ventas ha generado ha sido el Latte y el que menos el Espresso

# ### 2) ¿Cuál es el precio promedio por tipo de café?

# In[7]:


# Calcular el precio promedio de cada tipo de café
# Usamos groupby para agrupar por 'coffee_name' y calculamos la media de 'money'
precio_promedio_por_cafe = df.groupby('coffee_name')['money'].mean().sort_values(ascending=False)

# Convertir a DataFrame para que se vea como tabla
precio_promedio_por_cafe_df = precio_promedio_por_cafe.reset_index()
# Renombramos las columnas
precio_promedio_por_cafe_df.columns = ['Coffee Name', 'Mean Price']

# Mostrar la tabla
precio_promedio_por_cafe_df


# In[8]:


# Paleta de tonos marrones
brown_palette = ["#6F4E37", "#8B4513", "#A0522D", "#C68642", "#D2B48C", "#A0522D"]

# Barras simples con colores marrones
plt.figure(figsize=(8,5))
sns.barplot(
    data=precio_promedio_por_cafe_df,
    x='Mean Price',
    y='Coffee Name',
    palette=brown_palette
)

plt.title("Precio Promedio por Tipo de Café")
plt.xlabel("Precio Promedio ($)")
plt.ylabel("Tipo de Café")

# Añadir etiquetas con los valores
for index, value in enumerate(precio_promedio_por_cafe_df['Mean Price']):
    plt.text(value + 0.05, index, f"${value:,.2f}", va='center')

plt.tight_layout()
plt.show()


# - El café mas caro es el Hot Chocolate (36.07), y el más barato es el Espresso (21).
# 
# - El Espresso es el más barato y el que menos ventas tiene

# ### 3) ¿Cuál es el número de ventas por tipo de pago (cash vs card)?

# In[10]:


# Preparamos el DataFrame

total_por_pago = df['cash_type'].value_counts().reset_index()
total_por_pago.columns = ['Payment Type', 'Num Sales']

coffee_palette = ["#6F4E37", "#8B4513", "#A0522D", "#C68642", "#D2B48C"]


# Hacemos el Pie Chart 

plt.figure(figsize=(6,6))
plt.pie(
    total_por_pago['Num Sales'],
    labels=total_por_pago['Payment Type'],
    autopct='%1.1f%%',
    startangle=90,
    colors=coffee_palette[:len(total_por_pago)]
)

plt.title("Número de Ventas por Tipo de Pago")
plt.show()

# Barras Comparativas (valores absolutos)

sns.barplot(
    data=total_por_pago,
    x='Payment Type',
    y='Num Sales'
)

plt.title("Número de Ventas por Tipo de Pago")
plt.xlabel("Tipo de Pago")
plt.ylabel("Número de Ventas")

# Añadir etiquetas encima de cada barra

for index, value in enumerate(total_por_pago['Num Sales']):
    plt.text(index, value + 5, str(value), ha='center')

plt.tight_layout()
plt.show()

# Mostrar tabla

total_por_pago


# - ventas con tarjeta del 97,55%
# 
# - ventas en efectivo del 2,45%

# ### 4) ¿Cuál es la venta más alta y más baja registrada, y a qué café corresponde?

# In[11]:


# Ordenar todas las ventas de mayor a menor según el monto ('money')
df_ventas_ordenado= df.sort_values(by='money', ascending=False)
# Mostrar el DataFrame ordenado (las primeras filas serán las ventas más altas)
df_ventas_ordenado


# In[12]:


#Vamos a filtrar para que solo aparezcan las columnas cuyas ventas tienen el valor máximo, 40
ventas_40 = df[df['money'] == 40]

# Mostrar el resultado
ventas_40


# In[13]:


print(ventas_40.shape) 


# In[14]:


#Como hay 32 ventas con el valor máximo, vamos a calcular que tipo de cafe es el que genera más ventas de valor máximo

cafe_mas_maximas = ventas_40['coffee_name'].value_counts().reset_index()
cafe_mas_maximas.columns = ['Coffee Name', 'Number of Max Sales']
cafe_mas_maximas


# El Latte es el cafe que más ventas genera de valor máximo, además de ser el que más ventas genera en general sin tener en cuenta el beneficio de venta

# In[15]:


#Ahora vamos a hacer lo mismo con el valor mínimo

ventas_min = df[df['money'] == 18.12]

# Mostrar el resultado
ventas_min


# In[16]:


print(ventas_min.shape) 


# In[17]:


cafe_min = ventas_min['coffee_name'].value_counts().reset_index()
cafe_min.columns = ['Coffee Name', 'Number of Min Sales']
cafe_min


# El cafe que ha generado mas ventas de valor minimo, es el Espresso.

# ### 5) Desviación estándar de los precios

# In[18]:


desviacion_total = df['money'].std()
print("Desviación estándar de todos los precios:", desviacion_total)


# En promedio, los precios de las ventas se alejan unos 4.91 unidades monetarias del precio promedio. Esto indica una variabilidad moderada-alta: algunos cafés probablemente se venden a precios bastante distintos, quizá por tamaños, extras o promociones.

# In[19]:


# Calcular media y desviación estándar
stats_por_cafe = df.groupby('coffee_name')['money'].agg(['mean','std']).reset_index()
stats_por_cafe.columns = ['Coffee Name', 'Mean Price', 'Std Dev']

# Ordenar por desviación estándar (descendente)
stats_por_cafe = stats_por_cafe.sort_values(by='Std Dev', ascending=False)

# Gráfico con barras de media y líneas de desviación estándar
plt.figure(figsize=(8,5))
plt.barh(
    stats_por_cafe['Coffee Name'],
    stats_por_cafe['Mean Price'],
    xerr=stats_por_cafe['Std Dev'],
    color="#A0522D", alpha=0.8, ecolor="black", capsize=4
)

plt.title("Precio Promedio por Café con Desviación Estándar")
plt.xlabel("Precio Promedio ($)")
plt.ylabel("Tipo de Café")
plt.tight_layout()
plt.show()

# Mostrar tabla ordenada
stats_por_cafe


# La desviación estándar nos indica la variabilidad del precio de cada café:
# 
# - Cafés más variables:
# 
# Cortado (2.15) y Espresso (2.08): sus precios cambian más de una venta a otra.
# 
# - Cafés más estables:
# 
# Cocoa (1.31) y Hot Chocolate (1.53): se venden casi siempre a precios similares.
# 
# Los demás cafés (Latte, Cappuccino, Americano, Americano with Milk) tienen variabilidad intermedia, alrededor de 1.9–1.94.

# ### 6) ¿Qué porcentaje del total de ventas representa cada tipo de café?

# In[20]:


# Total de ventas por tipo de café
ventas_por_cafe = df.groupby('coffee_name')['money'].sum().reset_index()

# Calcular porcentaje sobre el total
ventas_por_cafe['Percentage'] = (ventas_por_cafe['money'] / ventas_por_cafe['money'].sum()) * 100

# Renombrar columnas para mayor claridad
ventas_por_cafe.columns = ['Coffee Name', 'Total Sales', 'Percentage (%)']

# Ordenar de mayor a menor
ventas_por_cafe = ventas_por_cafe.sort_values(by='Percentage (%)', ascending=False)

ventas_por_cafe


# In[21]:


# Calcular total de ventas por café
ventas_por_cafe = df.groupby('coffee_name')['money'].sum().reset_index()
ventas_por_cafe.columns = ['Coffee Name', 'Total Sales']

# Calcular porcentaje del total de ventas
ventas_por_cafe['Percentage'] = (ventas_por_cafe['Total Sales'] / ventas_por_cafe['Total Sales'].sum()) * 100


# In[22]:


# Ordenar por porcentaje para que la barra más pequeña quede abajo
ventas_por_cafe = ventas_por_cafe.sort_values(by="Percentage", ascending=True)

# Ajustar paleta a número de cafés
palette = sns.color_palette(brown_palette, n_colors=len(ventas_por_cafe))

plt.figure(figsize=(8,5))
sns.barplot(
    data=ventas_por_cafe,
    x="Percentage",
    y="Coffee Name",
    palette=palette
)

plt.title("Porcentaje del Total de Ventas por Tipo de Café")
plt.xlabel("Porcentaje (%)")
plt.ylabel("Tipo de Café")

# Etiquetas con porcentaje
for index, value in enumerate(ventas_por_cafe['Percentage']):
    plt.text(value + 0.5, index, f"{value:.1f}%", va='center')

plt.tight_layout()
plt.show()


# - Latte: 24.14%
# 
# - Americano with Milk: 21.89%
# 
# - Cappuccino: 15.62%
# 
# - Americano: 13.04%
# 
# - Hot Chocolate: 8.81%
# 
# - Cocoa: 7.52%
# 
# - Cortado: 6.52%
# 
# - Espresso: 2.43%
# 

# ### 7) ¿Existe alguna relación entre el tipo de café y el tipo de pago más usado?

# In[23]:


# Tabla de frecuencias cruzadas
relacion_cafe_pago = pd.crosstab(df['coffee_name'], df['cash_type'])

print(relacion_cafe_pago)


# In[24]:


# Aplicamos la prueba de Chi-cuadrado de independencia
# sobre la tabla de contingencia 'relacion_cafe_pago'
chi2, p, dof, expected = chi2_contingency(relacion_cafe_pago)

### Prueba Chi-cuadrado: Relación entre tipo de café y tipo de pago

print("Chi-cuadrado:", chi2)
print("p-valor:", p)


# Con esta prueba estadística verificamos si existe independencia entre las variables 
# **tipo de café** y **tipo de pago (cash/card)**.  
# 
# - Si el **p-valor < 0.05**, rechazamos la hipótesis nula → existe relación significativa.  
# - Si el **p-valor ≥ 0.05**, no hay evidencia suficiente para afirmar que exista relación.  

# Como p-valor>0.05,no hay una relación significativa (la preferencia de pago sería independiente del café).

# In[25]:


# Crear tabla cruzada (café vs tipo de pago)

cross_tab = pd.crosstab(df['coffee_name'], df['cash_type'])

# Ordenar cafés por total de ventas (opcional)
cross_tab = cross_tab.loc[cross_tab.sum(axis=1).sort_values(ascending=False).index]

# Gráfico de barras apiladas

plt.figure(figsize=(10,6))
cross_tab.plot(
    kind='bar',
    stacked=True,
    color=["#6F4E37", "#D2B48C"],   # tonos café
    width=0.7
)

plt.title("Relación entre Tipo de Café y Tipo de Pago")
plt.xlabel("Tipo de Café")
plt.ylabel("Número de Ventas")
plt.xticks(rotation=45, ha='right')
plt.legend(title="Tipo de Pago")
plt.tight_layout()
plt.show()


# Mostrar tabla

cross_tab


# ###  8) Analizar si el café más barato tiene más ventas que el más caro.

# **Tabla**

# In[26]:


# Calculamos precio promedio por tipo de café 
precio_promedio = df.groupby('coffee_name')['money'].mean().reset_index()
precio_promedio.columns = ['Coffee Name', 'Average Price']

# Identificamos el café más barato y más caro
cafe_mas_barato = precio_promedio.loc[precio_promedio['Average Price'].idxmin()]
cafe_mas_caro   = precio_promedio.loc[precio_promedio['Average Price'].idxmax()]

# Calculamos número de ventas por café 
ventas_por_cafe = df['coffee_name'].value_counts().reset_index()
ventas_por_cafe.columns = ['Coffee Name', 'Number of Sales']

# Calculamos total de ventas por café 
ventas_totales = df.groupby('coffee_name')['money'].sum().reset_index()
ventas_totales.columns = ['Coffee Name', 'Total Sales']

# Unimos toda la información 
comparacion = precio_promedio.merge(ventas_por_cafe, on='Coffee Name')
comparacion = comparacion.merge(ventas_totales, on='Coffee Name')

# Filtramos solo café más barato y más caro
comparacion_final = comparacion[comparacion['Coffee Name'].isin(
    [cafe_mas_barato['Coffee Name'], cafe_mas_caro['Coffee Name']]
)]

# Mostrar tabla final
comparacion_final


# **Gráfico de Barras**

# In[27]:


# Calculamos precio promedio por café

precios = df.groupby('coffee_name')['money'].mean()

# Calculamos café más barato y más caro
cafe_mas_barato = precios.idxmin()
cafe_mas_caro = precios.idxmax()

# Contamos número de ventas de esos cafés

ventas = df['coffee_name'].value_counts()
ventas_dos = ventas.loc[[cafe_mas_barato, cafe_mas_caro]]

# Creamos gráfico de barras

plt.figure(figsize=(6,4))
ventas_dos.plot(kind='bar', color=["#8B4513","#CD853F"], edgecolor="black")

plt.title("Número de Ventas: Café Más Barato vs Más Caro")
plt.ylabel("Número de Ventas")
plt.xlabel("Tipo de Café")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Mostramos tabla de apoyo
ventas_dos


# **Scatter Plot**

# In[28]:


# Calcular precio promedio y número de ventas por café

scatter_data = df.groupby('coffee_name').agg(
    mean_price=('money','mean'),
    total_sales=('coffee_name','count')
).reset_index()

# Scatter plot

plt.figure(figsize=(7,5))
plt.scatter(scatter_data['mean_price'], scatter_data['total_sales'],
            color="#8B4513", s=100, alpha=0.7, edgecolor="black")

# Etiquetas en los puntos
for i, row in scatter_data.iterrows():
    plt.text(row['mean_price']+0.05, row['total_sales'], row['coffee_name'], fontsize=8)

plt.title("Relación entre Precio Promedio y Número de Ventas")
plt.xlabel("Precio Promedio ($)")
plt.ylabel("Número de Ventas")
plt.tight_layout()
plt.show()

# Mostramos tabla
scatter_data.sort_values(by="total_sales",ascending=False)


# El Hot Chocolate, que es el cafe mas caro, tiene más ventas que el Espresso, el cafe mas barato.

# ### 9) ¿Qué café genera más ingresos totales a pesar de su precio individual?

# **Bubble Chart y Tabla**

# In[29]:


# Calculamos métricas clave por café

bubble_data = df.groupby('coffee_name').agg(
    mean_price=('money','mean'),
    total_sales=('coffee_name','count'),
    total_revenue=('money','sum')
).reset_index()


# Creamos Bubble chart

plt.figure(figsize=(8,6))
plt.scatter(
    bubble_data['mean_price'], bubble_data['total_sales'],
    s=bubble_data['total_revenue']/10,   # tamaño proporcional al revenue
    alpha=0.6, c="#A0522D", edgecolor="black"
)

# Etiquetas en cada burbuja
for i, row in bubble_data.iterrows():
    plt.text(row['mean_price']+0.05, row['total_sales'], row['coffee_name'], fontsize=8)

plt.title("Precio vs Ventas vs Ingresos Totales")
plt.xlabel("Precio Promedio ($)")
plt.ylabel("Número de Ventas")
plt.tight_layout()
plt.show()

# Tabla de apoyo
bubble_data.sort_values(by="total_revenue", ascending=False)


# El Latte es el que más ingresos genera a pesar de su precio individual 

# ### 10) ¿Qué mes ha generado más ventas?

# In[31]:


# Es opcional, pero nos aseguramos de tipos correctos 
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df['money'] = pd.to_numeric(df['money'], errors='coerce')

# Calculamos ventas totales por mes (número + nombre) 
ventas_por_mes = (
    df.dropna(subset=['date','money'])
      .groupby([df['date'].dt.month.rename('Month'),
                df['date'].dt.month_name().rename('Month Name')])['money']
      .sum()
      .reset_index()
)
ventas_por_mes.columns = ['Month', 'Month Name', 'Total Sales']

# Orden cronológico por nombre de mes (enero-diciembre) 
month_order = [
    'January','February','March','April','May','June',
    'July','August','September','October','November','December'
]
ventas_por_mes['Month Name'] = pd.Categorical(
    ventas_por_mes['Month Name'],
    categories=month_order,
    ordered=True
)
ventas_por_mes = ventas_por_mes.sort_values('Month Name').reset_index(drop=True)

# Paleta marrón adaptada al número de filas 
brown_palette = ["#6F4E37", "#8B4513", "#A0522D", "#C68642", "#D2B48C",
                 "#A0522D", "#6F4E37", "#8B4513", "#C68642", "#D2B48C",
                 "#A0522D", "#6F4E37"]
palette = sns.color_palette(brown_palette, n_colors=len(ventas_por_mes))

# Creamos gráfico de barras horizontales 
plt.figure(figsize=(8,5))
sns.barplot(
    data=ventas_por_mes,
    x='Total Sales',
    y='Month Name',
    palette=palette,
    order=ventas_por_mes['Month Name']
)

plt.title("Ventas Totales por Mes")
plt.xlabel("Total de Ventas ($)")
plt.ylabel("Mes")

# desplazamos el texto un 1% del máximo para que no se superponga
x_offset = ventas_por_mes['Total Sales'].max() * 0.01 if ventas_por_mes['Total Sales'].max() else 1
for index, value in enumerate(ventas_por_mes['Total Sales']):
    plt.text(value + x_offset, index, f"${value:,.0f}", va='center')

plt.tight_layout()
plt.show()

# Creamo tabla de apoyo (ordenada por Total Sales descendente) con porcentaje 
ventas_por_mes_tabla = ventas_por_mes.sort_values(by="Total Sales", ascending=False).copy()
ventas_por_mes_tabla['Percentage'] = ventas_por_mes_tabla['Total Sales'] / ventas_por_mes_tabla['Total Sales'].sum() * 100

# Mostramos tabla formateada (Jupyter)
display(
    ventas_por_mes_tabla.style.format({
        'Total Sales': '${:,.0f}',
        'Percentage': '{:.1f}%'
    })
)


# Marzo ha sido el mes con más ventas y Enero el que menos. 

# In[ ]:




