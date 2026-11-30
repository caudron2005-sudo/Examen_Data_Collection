import streamlit as st
import pandas as pd
import sqlite3
import os

st.set_page_config(page_title="Projet Data Collection", layout="wide")

st.title("Application de Collecte de Données - Examen")
st.markdown("Application de scraping, visualisation et évaluation des données.")

tab1, tab2, tab3, tab4 = st.tabs([
    "1. Collecte de données", 
    "2. Importation no-code", 
    "3. Tableau de bord", 
    "4. Formulaire d'évaluation"
])

with tab1:
    st.header("Collecte de données")
    st.info("Le scraping complet via Selenium a été effectué sur Google Colab (voir le notebook fourni dans le repo).")
    
    st.subheader("Données déjà collectées")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.write("**Books to Scrape**")
        st.write("998 livres collectés.")
    with col2:
        st.write("**Gaaraas**")
        st.write("243 voitures collectées.")
    with col3:
        st.write("**Dakar-Auto**")
        st.write("Données collectées via Selenium.")
        
    st.write("Vous pouvez visualiser ces données dans l'onglet 'Tableau de bord'.")

with tab2:
    st.header("Télécharger les données brutes (non nettoyées)")
    st.write("Books, Gaaraas et Dakar-Auto : export de l'extension Web Scraper.")
    
    st.subheader("Books to Scrape")
    try:
        df_books_raw = pd.read_csv('books_raw_webscraper1.csv')
        st.write(f"{df_books_raw.shape[0]} lignes, {df_books_raw.shape[1]} colonnes")
        st.dataframe(df_books_raw, use_container_width=True)
        
        with open('books_raw_webscraper1.csv', 'rb') as f:
            st.download_button(
                label="Télécharger Books to Scrape",
                data=f,
                file_name='books_raw_webscraper1.csv',
                mime='text/csv',
            )
    except FileNotFoundError:
        st.warning("Le fichier books_raw_webscraper1.csv n'est pas encore disponible.")
        
    st.subheader("Gaaraas")
    try:
        df_gaaraas_raw = pd.read_csv('gaaraas_raw_webscraper.csv')
        st.write(f"{df_gaaraas_raw.shape[0]} lignes, {df_gaaraas_raw.shape[1]} colonnes")
        st.dataframe(df_gaaraas_raw, use_container_width=True)
        
        with open('gaaraas_raw_webscraper.csv', 'rb') as f:
            st.download_button(
                label="Télécharger Gaaraas",
                data=f,
                file_name='gaaraas_raw_webscraper.csv',
                mime='text/csv',
            )
    except FileNotFoundError:
        st.warning("Le fichier gaaraas_raw_webscraper.csv n'est pas encore disponible.")

    st.subheader("Dakar-Auto")
    try:
        df_dakar_raw = pd.read_csv('dakar_auto_raw_webscraper.csv')
        st.write(f"{df_dakar_raw.shape[0]} lignes, {df_dakar_raw.shape[1]} colonnes")
        st.dataframe(df_dakar_raw, use_container_width=True)
        
        with open('dakar_auto_raw_webscraper.csv', 'rb') as f:
            st.download_button(
                label="Télécharger Dakar-Auto",
                data=f,
                file_name='dakar_auto_raw_webscraper.csv',
                mime='text/csv',
            )
    except FileNotFoundError:
        st.warning("Le fichier dakar_auto_raw_webscraper.csv n'est pas encore disponible.")

with tab3:
    st.header("Dashboard des données nettoyées")
    
    source = st.selectbox("Choisir une source de données", ["Books to Scrape", "Gaaraas Auto", "Dakar-Auto"])
    
    if source == "Books to Scrape":
        if os.path.exists('data/books_clean.csv'):
            df_books = pd.read_csv('data/books_clean.csv')
            st.write(f"Total : {len(df_books)} livres.")
            st.dataframe(df_books.head(20))
            st.subheader("Prix des livres")
            st.bar_chart(df_books['V2_prix'].head(20))
        else:
            st.error("Fichier books_clean.csv introuvable dans data/")
            
    elif source == "Gaaraas Auto":
        if os.path.exists('data/gaaraas_clean.csv'):
            df_gaaraas = pd.read_csv('data/gaaraas_clean.csv')
            st.write(f"Total : {len(df_gaaraas)} voitures.")
            st.dataframe(df_gaaraas.head(20))
            st.subheader("Répartition des marques")
            st.bar_chart(df_gaaraas['V1_marque'].value_counts().head(10))
        else:
            st.error("Fichier gaaraas_clean.csv introuvable dans data/")

    elif source == "Dakar-Auto":
        if os.path.exists('data/dakar_auto_clean.csv'):
            df_dakar = pd.read_csv('data/dakar_auto_clean.csv')
            st.write(f"Total : {len(df_dakar)} voitures.")
            st.dataframe(df_dakar.head(20))
            st.subheader("Types de véhicules")
            st.bar_chart(df_dakar['V3_type_vehicule'].value_counts().head(10))
        else:
            st.error("Fichier dakar_auto_clean.csv introuvable dans data/")

with tab4:
    st.header("Formulaires d'évaluation")
    st.write("Merci de donner votre avis sur cette application.")
    
    st.subheader("Formulaire Kobo")
    st.markdown("[Cliquez ici pour accéder au formulaire Kobo](https://ee-eu.kobotoolbox.org/x/ex9p5OyF)")
    
    st.subheader("Formulaire Google Forms")
    st.markdown("[Cliquez ici pour accéder au formulaire Google Forms](https://forms.gle/3vg95FNpRBSqUdaP9)")
