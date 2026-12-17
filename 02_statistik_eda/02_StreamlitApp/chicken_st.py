import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from statsmodels.stats.multicomp import pairwise_tukeyhsd


### App initialisieren

st.set_page_config(
    page_title="Chicken Weight",
    layout="wide",
    initial_sidebar_state="expanded"
    )


#@st.cache_data
def load_data():
    return pd.read_csv("chicken.csv")

df = load_data()


### Dataframe für die ANOVA Ergebnisse
df_Alt = df[df["Altersgruppen"] == "Alt"]

tukey = pairwise_tukeyhsd(endog=df_Alt["gewicht"],
                          groups=df_Alt["Futtertyp"],
                          alpha=0.01)

## Ergbnistabelle in DataFrame umwandeln
tukey_df = pd.DataFrame(data=tukey._results_table.data[1:], 
                         columns=tukey._results_table.data[0])

### Datenframe anpassen für Streamlit
anova_results=tukey_df[["group1", "group2", "meandiff", "reject"]]

### Replace True False
anova_results["reject"] = anova_results["reject"].replace({
    False: "Nein",
    True: "Ja"
})

## Spaltennamen anpassen
anova_results = anova_results.rename(columns={
    "group1": "Gruppe A", 
    "group2": "Gruppe B",
    "meandiff": "Gewichtsunterschied",
    "reject": "Signifikanter Unterschied?"
})



### Seite einrichten

tab1, tab2, tab3 = st.tabs(["Ergebnisse", "Methodenbericht", "Zusammenfassung"])

with tab1:
    st.title("Ergebnisse")
    st.divider()

    st.markdown("### Auswahl der Darstellung")
    graph_type = st.selectbox(
        "Auswahl der Darstellung", [
        "Gewichtsentwicklung nach Futtertyp", "Unterschiede im Gewicht nach Alter"],
        label_visibility="collapsed")
    st.divider()

    tab1_col1, tab1_col2 = st.columns([2, 1])


with tab2:
    st.title("Methodenbericht")
    st.divider()

with tab3:
    st.title("Ergebnisse")
    st.divider()

### Graphiken erstellen
if graph_type=="Gewichtsentwicklung nach Futtertyp":

    with tab1_col1:

        st.subheader("Gewichtsentwicklung nach Futtertyp")

        fig, ax = plt.subplots()

        sns.lineplot(
            data=df,
            x="alter", 
            y="Mean Weight",
            hue="Futtertyp"
            )
        
        st.pyplot(fig)

else:    

    with tab1_col1:

        st.subheader("Gewichtsunterschiede zwischen den Altersgruppen")

        fig, ax = plt.subplots()

        sns.barplot(
            data=df,
            x="Altersgruppen",
            y="gewicht",
            hue="Futtertyp"
        )

        st.pyplot(fig)



### Kennzahlen ausgeben

if graph_type=="Gewichtsentwicklung nach Futtertyp":

    with tab1_col2:
        st.subheader("Kennzahlen")
        aggregiert = df.groupby("Futtertyp")["gewicht"].agg(["mean", "std", "count"]).reset_index()
        aggregiert.columns = ["Futtertyp", "Mittelwert", "Standardabweichung", "Anzahl Beobachtungen"]

        st.dataframe(
                aggregiert.style.format({
                "Mittelwert": "{:.1f}",
                "Standardabweichung": "{:.1f}"      
                })
        )  


else:
    with tab1_col2:
        st.subheader("Unterschiede zwischen alten Hühnern (ANOVA)")
        st.dataframe(anova_results)


### Methodenbericht erstellen
with tab2:
    st.markdown("""
    **Fallzahlen**
    - N(Hühner) = 49
    - N(Beobachtungen) = 565

    **Statistische Details zur ANOVA**
    - Gruppen normalverteilt (wobei Futtertyp nur ganz knapp an 5% Grenze)
    - Heteroskedastizität -> Welch
    - Statistisch signifikante Gruppenunterschiede

    **Methodisch offene Fragen**
    - Fehlende Altersinformationen bei Huhn 13
    - Für 6 Hühner keine vollständige Beobachtungsreihen (Huhn 1, 2, 3, 7, 8 (alle Futtertyp 1), 41 (Futtertyp 4))
    - Bei Hühnern des mittlern Alters zeigen sich einige Ausreißer bei Futtertyp 1, Futtertyp 2, Futtertyp 3 sowie ein Ausreißer bei Futtertyp 4 im hohen Alter)
    """)

### Zusammenfassung der Ergebnisse und Empfehlungen
with tab3:
    st.markdown("""
    
    **Zentrale Ergebnisse**
    - Futtertyp 3 führt zu höchsten Gewichtsentwicklung
    - Futtertyp 3 > Futtertyp 4 > Futtertyp 2 > Futtertyp 1
    - Unterschied zwischn FT 3 & FT4 statistisch nicht signifikant bei älteren Hühnern
    - Unterschied dieser beiden zu FT 2 aber nur für FT 4 statistisch signifikant

    **Handlungsempfehlungen**
    
    to be continued...
    """)