import pandas as pd
import plotly.express as px

# 1. DATI DI ESEMPIO per il Profilo di Stress Medio
# NB: Sulla scala IPSS-R (0-4), un punteggio più alto su 'Stress' e 'Accademico'
# indica più stress. Un punteggio più basso su 'Coping' indica minore capacità di affrontare lo stress.
# Per chiarezza, rinominiamo "Coping" come "Difficoltà nel Coping" nel grafico.

data_radar = {
    'Dimensione': ['Stress (Generale)', 'Difficoltà nel Coping', 'Stress Accademico'],
    # Punteggi medi simulati: Accademico è il più alto, Coping (difficoltà) è il più basso
    'Punteggio Medio': [2.58, 1.85, 3.12]
}

df_radar = pd.DataFrame(data_radar)

# Per tracciare un Radar Chart con un solo punto (il profilo medio del campione),
# dobbiamo aggiungere una colonna "Gruppo"
df_radar['Campione'] = 'Studente Medio'

# 2. CREAZIONE DEL GRAFICO A RAGNATE LA (RADAR CHART)
fig_radar = px.line_polar(
    df_radar,
    r='Punteggio Medio',  # I valori (distanza dal centro)
    theta='Dimensione',   # Le categorie (gli angoli del poligono)
    line_close=True,      # Chiudere la linea per formare un poligono
    color='Campione',
    title='Profilo di Stress Percepito (IPSS-R) dello Studente Medio'
)

# Impostazioni di Layout
# Fissiamo il range radiale (r) da 0 a 4 (il massimo della scala)
fig_radar.update_traces(fill='toself', opacity=0.6)
fig_radar.update_layout(
    polar=dict(
        radialaxis=dict(
            visible=True,
            range=[0, 4], # Scala di riferimento da 0 a 4 (valore massimo)
            tickvals=[1, 2, 3, 4]
        )),
    showlegend=False
)

# 3. SALVATAGGIO DEL GRAFICO COME FILE HTML
fig_radar.write_html("index.html")

print("Grafico radar salvato come index.html!")