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

# --- ONGLET 2 : SCRAPING MULTI-PAGES ---
with tab2:
    st.header("Scraper des données sur plusieurs pages")
    st.write("Choisissez le site et le nombre de pages à parcourir.")
    
    site = st.selectbox("Site à scraper", ["Livres (books.toscrape.com)", "Voitures (gaaraas.com)", "Voitures (dakar-auto.com)"])
    nb_pages = st.slider("Nombre de pages à parcourir :", min_value=1, max_value=10, value=2)
    
    if st.button("Lancer le scraping"):
        with st.spinner("Scraping en cours..."):
            import requests
            from bs4 import BeautifulSoup
            
            data_live = []
            
            if site == "Livres (books.toscrape.com)":
                for i in range(1, nb_pages + 1):
                    url = f"https://books.toscrape.com/catalogue/page-{i}.html"
                    reponse = requests.get(url)
                    soup = BeautifulSoup(reponse.text, 'html.parser')
                    for livre in soup.find_all('article', class_='product_pod'):
                        data_live.append({
                            'Titre': livre.find('h3').find('a')['title'],
                            'Prix': livre.find('p', class_='price_color').text
                        })
                        
            elif site == "Voitures (gaaraas.com)":
                for i in range(1, nb_pages + 1):
                    url = f"https://www.gaaraas.com/fr/users/dakar-auto?page={i}"
                    reponse = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
                    soup = BeautifulSoup(reponse.text, 'html.parser')
                    for card in soup.find_all('div', class_='common-ad-card'):
                        data_live.append({
                            'Annonce': card.text.strip().replace('\n', ' | ')
                        })
                        
            elif site == "Voitures (dakar-auto.com)":
                for i in range(1, nb_pages + 1):
                    url = f"https://dakar-auto.com/senegal/voitures-4?page={i}"
                    reponse = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
                    soup = BeautifulSoup(reponse.text, 'html.parser')
                    for h2 in soup.find_all('h2'):
                        data_live.append({
                            'Annonce': h2.text.strip()
                        })

            if len(data_live) > 0:
                df_live = pd.DataFrame(data_live)
                st.success(f"Scraping terminé ! {len(df_live)} éléments récupérés.")
                st.dataframe(df_live, use_container_width=True)
                
                csv_live = df_live.to_csv(index=False).encode('utf-8')
                st.download_button(
                    label="Télécharger ces données",
                    data=csv_live,
                    file_name='donnees_live_scraped.csv',
                    mime='text/csv',
                )
            else:
                st.error("Le site a bloqué la requête ou aucune donnée n'a été trouvée. Veuillez utiliser le notebook Colab avec Selenium.")

with tab3:
    st.header("Télécharger les données brutes (Web Scraper)")
    st.write("Les fichiers ci-dessous ont été extraits avec l'extension Chrome 'Web Scraper' (sans nettoyage).")
    
    st.subheader("Données brutes Books to Scrape")
    try:
        df_books_raw = pd.read_csv('books_raw_webscraper1.csv')
        st.write(f"{df_books_raw.shape[0]} lignes, {df_books_raw.shape[1]} colonnes")
        st.dataframe(df_books_raw, use_container_width=True)
        with open('books_raw_webscraper1.csv', 'rb') as f:
            st.download_button(label="Télécharger books_raw_webscraper1.csv", data=f, file_name='books_raw_webscraper1.csv', mime='text/csv')
    except FileNotFoundError:
        st.warning("Fichier introuvable.")
        
    st.subheader("Données brutes Gaaraas")
    try:
        df_gaaraas_raw = pd.read_csv('gaaraas_raw_webscraper.csv')
        st.write(f"{df_gaaraas_raw.shape[0]} lignes, {df_gaaraas_raw.shape[1]} colonnes")
        st.dataframe(df_gaaraas_raw, use_container_width=True)
        with open('gaaraas_raw_webscraper.csv', 'rb') as f:
            st.download_button(label="Télécharger gaaraas_raw_webscraper.csv", data=f, file_name='gaaraas_raw_webscraper.csv', mime='text/csv')
    except FileNotFoundError:
        st.warning("Fichier introuvable.")

    st.subheader("Données brutes Dakar-Auto")
    try:
        df_dakar_raw = pd.read_csv('dakar_auto_raw_webscraper.csv')
        st.write(f"{df_dakar_raw.shape[0]} lignes, {df_dakar_raw.shape[1]} colonnes")
        st.dataframe(df_dakar_raw, use_container_width=True)
        with open('dakar_auto_raw_webscraper.csv', 'rb') as f:
            st.download_button(label="Télécharger dakar_auto_raw_webscraper.csv", data=f, file_name='dakar_auto_raw_webscraper.csv', mime='text/csv')
    except FileNotFoundError:
        st.warning("Fichier introuvable.")

with tab4:
    st.header("Dashboard des données nettoyées")
    st.write("Données collectées avec Selenium puis nettoyées.")
    
    source = st.selectbox("Choisir une source de données", ["Books to Scrape", "Gaaraas Auto", "Dakar-Auto"])
    
    if source == "Books to Scrape":
        if os.path.exists('data/books_clean.csv'):
            df_books = pd.read_csv('data/books_clean.csv')
            
            # Filtres interactifs (comme sur la capture)
            st.subheader("Filtres")
            col_f1, col_f2 = st.columns(2)
            with col_f1:
                categorie = st.selectbox("Catégorie", ["Toutes"] + list(df_books['V8_categorie'].unique()))
            with col_f2:
                prix_min, prix_max = st.slider("Fourchette de prix (£)", 
                                               float(df_books['V2_prix'].min()), 
                                               float(df_books['V2_prix'].max()), 
                                               (float(df_books['V2_prix'].min()), float(df_books['V2_prix'].max())))
            
            # Application des filtres
            df_filtered = df_books.copy()
            if categorie != "Toutes":
                df_filtered = df_filtered[df_filtered['V8_categorie'] == categorie]
            df_filtered = df_filtered[(df_filtered['V2_prix'] >= prix_min) & (df_filtered['V2_prix'] <= prix_max)]
            
            # Métriques (KPI)
            st.divider()
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Livres", len(df_filtered))
            col2.metric("Prix moyen", f"£{df_filtered['V2_prix'].mean():.2f}")
            col3.metric("Note moyenne", f"{df_filtered['V5_note'].map({'One':1, 'Two':2, 'Three':3, 'Four':4, 'Five':5}).mean():.2f} / 5")
            col4.metric("En stock", f"{(df_filtered['V3_dispo'] == 'In stock').mean() * 100:.0f} %")
            
            # Graphiques
            st.divider()
            col_g1, col_g2 = st.columns(2)
            with col_g1:
                st.subheader("Répartition des notes")
                st.bar_chart(df_filtered['V5_note'].value_counts())
            with col_g2:
                st.subheader("Prix moyen selon la note (£)")
                st.bar_chart(df_filtered.groupby('V5_note')['V2_prix'].mean())
                
            st.subheader("Prix moyen par catégorie (10 catégories les plus fournies, £)")
            st.bar_chart(df_filtered.groupby('V8_categorie')['V2_prix'].mean().sort_values(ascending=False).head(10))
            
            with st.expander("Voir le tableau des données"):
                st.dataframe(df_filtered, use_container_width=True)
                
        else:
            st.error("Fichier books_clean.csv introuvable dans data/")
            
    elif source == "Gaaraas Auto":
        if os.path.exists('data/gaaraas_clean.csv'):
            df_gaaraas = pd.read_csv('data/gaaraas_clean.csv')
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Voitures", len(df_gaaraas))
            col2.metric("Prix Moyen (FCFA)", f"{df_gaaraas['V4_prix'].mean():,.0f}")
            col3.metric("Marques", df_gaaraas['V1_marque'].nunique())
            
            st.divider()
            col_g1, col_g2 = st.columns(2)
            with col_g1:
                st.subheader("Top 10 des marques")
                st.bar_chart(df_gaaraas['V1_marque'].value_counts().head(10))
            with col_g2:
                st.subheader("Boîte de vitesses")
                st.bar_chart(df_gaaraas['V6_boite_vitesses'].value_counts())
                
            with st.expander("Voir le tableau des données"):
                st.dataframe(df_gaaraas, use_container_width=True)
        else:
            st.error("Fichier gaaraas_clean.csv introuvable dans data/")

    elif source == "Dakar-Auto":
        if os.path.exists('data/dakar_auto_clean.csv'):
            df_dakar = pd.read_csv('data/dakar_auto_clean.csv')
            
            col1, col2, col3 = st.columns(3)
            col1.metric("Total Voitures", len(df_dakar))
            col2.metric("Prix Moyen (FCFA)", f"{df_dakar['V2_prix'].mean():,.0f}")
            col3.metric("Types de véhicules", df_dakar['V3_type_vehicule'].nunique())
            
            st.divider()
            st.subheader("Répartition par type de véhicule")
            st.bar_chart(df_dakar['V3_type_vehicule'].value_counts().head(10))
            
            with st.expander("Voir le tableau des données"):
                st.dataframe(df_dakar, use_container_width=True)
        else:
            st.error("Fichier dakar_auto_clean.csv introuvable dans data/")

with tab5:
    st.header("Formulaires d'évaluation")
    st.subheader("Formulaire Kobo")
    st.markdown("[Cliquez ici pour accéder au formulaire Kobo](https://ee-eu.kobotoolbox.org/x/ex9p5OyF)")
    st.subheader("Formulaire Google Forms")
    st.markdown("[Cliquez ici pour accéder au formulaire Google Forms](https://forms.gle/3vg95FNpRBSqUdaP9)")
