import streamlit as st

# Configuration de la page
st.set_page_config(page_title="Portfolio_MM6C", page_icon="💼", layout="wide")

# Sidebar 
st.sidebar.title("👤 Profil")
st.sidebar.write("Passionné par les sciences spatiales et spécialisé en géomatique et géographie physique (option biogéographie), je maîtrise les outils SIG et les technologies de collecte de données. Grâce à mon parcours académique et mes certifications, j’apporte une expertise solide en analyse spatiale et en missions de terrain, avec la volonté de relever de nouveaux défis professionnels.")
st.sidebar.write("**Objectif :** Transformer les données en solutions concrètes")

st.sidebar.markdown("---")  # Ligne de séparation

# Section Contact
st.sidebar.title("Contact")
st.sidebar.write("📩 Email : mouhamadouc47@gmail.com")
st.sidebar.write("🌐 LinkedIn : [linkedin.com/in/MouhamadouCisse](https://www.linkedin.com/in/mouhamadou-malick-ciss%C3%A9-51133a35a/)")
st.sidebar.write("🐙 GitHub : [github.com/mouhamadou6c](https://github.com/dashboard)")

# Canvas principal
st.title("Mouhamadou Malick CISSE")

# Section Profil
st.write("""
Etudiant en Géomatique & Géographie passionné par les etudes spatiales, environnementales et l'informatique.""")

st.markdown("---")  # Ligne de séparation

# Section Compétences
st.header("🛠️ Compétences :")
st.write (""" - **Maîtrise des SIG (ArcGIS, QGIS,Google Earth)**
- **Collecte et traitement de données spatiales**         (Mobile Topographer, Locus Map, KoboCollect, QField, Autres)
- **Analyse biogéographique et environnementale** 
- **Cartographie thématique et modélisation spatiale**
- **Outils bureautiques et infographiques (Canva, Photoshop, Illustrator,Excel,Word, PowerPoint)**
- **Bases de données spatiales (PgAdmin 4,Looping)**
- **Traiment d'images-photogrammétrie-(PIX4D, Agisoft)**
- **Programmation en Python**
- **Télédétection sous ERDAS & QGIS**
- **Topographie (StationTotal & GPS )**
- **Conduire un drone et Planification de mission de vol sous Qgrouncontrol & PIXAD**
- **Dessin de plan avec AutoCAD & Sketchup (3D)**
""")

st.markdown("---")

# Section Projets
st.header("📂 Projets :")
st.subheader("1. Projet académique: collecte des infrastructures scolaires du Grand Dakar et leur cartographie")
st.write(""" - Collecte de données terrain à l’aide d’application Qfield
- Analyse des données sous QGIS 
- Production de cartes pour la présentation des résultats """)
st.subheader("2. Projet académique : collecte des services commerciaux dans la commune de Geule Tapée_Fass_Colobane.")
st.write("""- Collecte de données sur terrain avec locus et mobile topographer 
- Traitement des données sous ARGIS
- Production de documents et de cartes thématiques des résultats """)

st.markdown("---")

#section formations
st.subheader("📚 Formations : ")
st.write(""" -- **Master 1 en Géographie Physique,Biogéographie : 2025-2026**""")
st.write (""" Université Cheikh Anta Diop (UCAD)""")
st.write ("""-- **BTS en Géomatique: 2025-2026**""")
st.write ("""Centre d’Entrepreneuriat et de Developpement Technique, le G15""")
st.write ("""-- **Badges de MOOC JEUNES AMP(via MOOC):« Engagement Citoyen des Jeunes à la conservation des aires marines protégées » (Janvier 2026)**""")
st.write("""Plateforme moocjeunesamp.com (Cégep de la Gaspésie et des îles_Canada)""")
st.write ("""-- **Certificat en Cartographie et SIG sous QGIS:Mars 2023** """) 
st.write("""Geo Tech Dev en collaboration avec SENGEOTIC""")
st.write("""-- **Certificat en Informatique et Internet :2024**""")
st.write("""Plateforme Force N """)
st.write ("""-- **Certificat en Informatique Bureautique et 
Infographie :2023**""")
st.write ("""centre LITA """)
st.write ("""-- **Entrpreuneuriat_Marketing Digital: Avril 2023, UCAD**""")
st.write ("""GIVE1 project""")

st.markdown("---")

#section centre d'intérêts 
st.subheader("🧠 Intérêts : ")
st.write (""" - Exploration des nouvelles technologies 
SIG et outils de cartographie
- Études spatiales et géographiques.
- Activités sportives""")





