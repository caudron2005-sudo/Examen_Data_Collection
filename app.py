import streamlit as st
import pandas as pd
import sqlite3
import os

st.set_page_config(page_title="Projet Data Collection", layout="wide")

st.title("Application de Collecte de Données - Examen")
st.markdown("Cette application permet de collecter, télécharger et visualiser des données.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "1. Présentation & Données", 
    "2. Scraper en direct",
    "3. Importation no-code", 
    "4. Tableau de bord", 
    "5. Formulaire d'évaluation"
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
        st.write("100 voitures collectées.")
        
    st.write("Vous pouvez visualiser ces données dans l'onglet 'Tableau de bord'.")

with tab2:
    st.header("Scraper des données sur plusieurs pages")
    st.write("Choisissez le nombre de pages à parcourir pour extraire les livres en direct.")
    
    nb_pages = st.slider("Nombre de pages (Books to Scrape) :", min_value=1, max_value=10, value=2)
    
    if st.button("Lancer le scraping en direct"):
        with st.spinner("Scraping en cours..."):
            import requests
            from bs4 import BeautifulSoup
            
            data_live = []
            for i in range(1, nb_pages + 1):
                url = f"https://books.toscrape.com/catalogue/page-{i}.html"
                reponse = requests.get(url)
                soup = BeautifulSoup(reponse.text, 'html.parser')
                
                for livre in soup.find_all('article', class_='product_pod'):
                    titre = livre.find('h3').find('a')['title']
                    prix = livre.find('p', class_='price_color').text
                    data_live.append({'Titre': titre, 'Prix': prix})
            
            df_live = pd.DataFrame(data_live)
            st.success(f"Scraping terminé ! {len(df_live)} livres récupérés.")
            st.dataframe(df_live, use_container_width=True)
            
            csv_live = df_live.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Télécharger ces données",
                data=csv_live,
                file_name='books_live_scraped.csv',
                mime='text/csv',
            )

with tab3:
    st.header("Télécharger les données brutes (Web Scraper)")
    st.write("Les fichiers ci-dessous ont été extraits avec l'extension Chrome 'Web Scraper' (sans nettoyage).")
    
    st.subheader("Données brutes Books to Scrape")
    try:
        df_books_raw = pd.read_csv('books_raw_webscraper1.csv')
        st.write(f"{df_books_raw.shape[0]} lignes, {df_books_raw.shape[1]} colonnes")
        st.dataframe(df_books_raw, use_container_width=True)
        
        with open('books_raw_webscraper1.csv', 'rb') as f:
            st.download_button(
                label="Télécharger books_raw_webscraper1.csv",
                data=f,
                file_name='books_raw_webscraper1.csv',
                mime='text/csv',
            )
    except FileNotFoundError:
        st.warning("Le fichier books_raw_webscraper1.csv n'est pas encore disponible.")
        
    st.subheader("Données brutes Gaaraas")
    try:
        df_gaaraas_raw = pd.read_csv('gaaraas_raw_webscraper.csv')
        st.write(f"{df_gaaraas_raw.shape[0]} lignes, {df_gaaraas_raw.shape[1]} colonnes")
        st.dataframe(df_gaaraas_raw, use_container_width=True)
        
        with open('gaaraas_raw_webscraper.csv', 'rb') as f:
            st.download_button(
                label="Télécharger gaaraas_raw_webscraper.csv",
                data=f,
                file_name='gaaraas_raw_webscraper.csv',
                mime='text/csv',
            )
    except FileNotFoundError:
        st.warning("Le fichier gaaraas_raw_webscraper.csv n'est pas encore disponible.")

    st.subheader("Données brutes Dakar-Auto")
    try:
        df_dakar_raw = pd.read_csv('dakar_auto_raw_webscraper.csv')
        st.write(f"{df_dakar_raw.shape[0]} lignes, {df_dakar_raw.shape[1]} colonnes")
        st.dataframe(df_dakar_raw, use_container_width=True)
        
        with open('dakar_auto_raw_webscraper.csv', 'rb') as f:
            st.download_button(
                label="Télécharger dakar_auto_raw_webscraper.csv",
                data=f,
                file_name='dakar_auto_raw_webscraper.csv',
                mime='text/csv',
            )
    except FileNotFoundError:
        st.warning("Le fichier dakar_auto_raw_webscraper.csv n'est pas encore disponible.")

with tab4:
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

with tab5:
    st.header("Formulaires d'évaluation")
    st.write("Merci de donner votre avis sur cette application.")
    
    st.subheader("Formulaire Kobo")
    st.markdown("[Cliquez ici pour accéder au formulaire Kobo](https://ee-eu.kobotoolbox.org/x/ex9p5OyF)")
    
    st.subheader("Formulaire Google Forms")
    st.markdown("[Cliquez ici pour accéder au formulaire Google Forms](https://forms.gle/3vg95FNpRBSqUdaP9)")
