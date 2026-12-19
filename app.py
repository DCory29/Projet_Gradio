
import os
import json
import time
import gradio as gr

static_md_content = """
![Bannière The Help](https://dcory29.github.io/Projet_Htlm/images/banniere.svg)

# La Couleur des sentiments

*Sujet de Master*

Bienvenue sur mon site, consacré à *The Help* (en français *La Couleur des sentiments*), roman de Kathryn Stockett publié en 2009 et adapté au cinéma par Tate Taylor en 2011.

## Problématique

Comment *The Help* représente-t-il les rapports de race, de genre et de classe dans le Sud ségrégationniste et quelles critiques cette représentation a-t-elle suscitées ?

## Plan du site

- **Contexte** : Mississippi, lois Jim Crow, travail domestique
- **Personnages** : les trois voix du récit
- **Thèmes** : race, genre, classe, parole et écriture
- **Réception** : succès, adaptation, controverses
- **Bibliographie** : références et fichier BibTeX
- **Contact**

## Lien extérieur

Mon université : [UBO – Université de Bretagne Occidentale](https://www.univ-brest.fr)

---

© 2026 Jazlin Duncan
"""

static_md_contexte = """
# Contexte

*Chapitre 1 – Mémoire de Master, UBO*

## Le roman et le film

L’histoire se déroule à Jackson, dans le Mississippi, entre 1962 et 1964. Elle suit des employées domestiques noires au service de familles blanches, et une jeune femme blanche, Skeeter, qui décide de recueillir leurs témoignages.

- **Roman :** Kathryn Stockett, 2009.
- **Film :** Tate Taylor, 2011, avec Viola Davis, Octavia Spencer et Emma Stone.

## Cadre historique

![Chronologie](https://dcory29.github.io/Projet_Htlm/images/chronologie.svg)

Le récit s’inscrit dans la période des luttes pour les droits civiques et de la ségrégation légale (lois Jim Crow). Medgar Evers, militant de la [NAACP](https://naacp.org/), est assassiné à Jackson en 1963, un événement qui apparaît dans l’histoire.

### Le travail domestique dans le Sud

Une grande partie des femmes noires du Sud occupaient des emplois domestiques, mal payés et peu protégés : un enjeu central du roman.

### Liens utiles

- [La Couleur des sentiments (Wikipédia)](https://fr.wikipedia.org/wiki/La_Couleur_des_sentiments)
- [Jim Crow Museum](https://www.ferris.edu/jimcrow/)

---

© 2026 Jazlin Duncan
"""

static_md_personnages = """
# Personnages

*Chapitre 2 – Mémoire de Master, UBO*

## Trois voix narratives

![Les trois narratrices](https://dcory29.github.io/Projet_Htlm/images/voix.svg)

| Personnage | Rôle | Pistes d’analyse |
|---|---|---|
| Aibileen Clark | Domestique noire, élève les enfants de ses employeurs | Maternage, deuil, prise de parole |
| Minny Jackson | Domestique noire, franc-parler | Résistance, humour, violence domestique |
| Eugenia « Skeeter » Phelan | Jeune femme blanche, aspirante écrivaine | Position de la narratrice blanche, « sauveur blanc » |
| Hilly Holbrook | Antagoniste, figure de la ségrégation | Pouvoir social, racisme |

---

© 2026 Jazlin Duncan
"""

static_md_themes = """
# Thèmes

*Chapitre 3 – Mémoire de Master, UBO*

## Race et ségrégation

Le roman met en évidence les inégalités raciales et les discriminations subies par les femmes afro-américaines dans le Mississippi des années 1960.

## Genre et condition féminine

L’œuvre interroge la place des femmes dans la société américaine, les attentes sociales et les rapports de domination.

## Classe sociale et travail domestique

Les relations entre les domestiques noires et leurs employeurs blancs révèlent les inégalités économiques et sociales.

## Parole et écriture

La collecte des témoignages permet aux domestiques de raconter leurs expériences. L’écriture devient un moyen de résistance et de dénonciation.

## Représentation et rapports de pouvoir

Le récit soulève la question de la légitimité de la parole et de la représentation des femmes noires à travers le regard d’une autrice blanche.

---

© 2026 Jazlin Duncan
"""


static_md_reception = """
# Réception

*Chapitre 4 – Mémoire de Master, UBO*

![Illustration de la réception de The Help](https://dcory29.github.io/Projet_Htlm/images/reception.jpg)

## Succès public

Le roman a connu un grand succès de librairie. Le film a obtenu plusieurs nominations aux Oscars 2012, et Octavia Spencer a remporté l’Oscar du meilleur second rôle féminin.

## Critiques et controverses

- L’*Association of Black Women Historians* a publié en 2011 une déclaration critiquant la représentation des femmes noires et l’image du Sud dans le film.
- Débat sur le « récit du sauveur blanc » (*white savior*).
- Une employée domestique a intenté un procès à l’autrice en estimant qu’un personnage s’inspirait d’elle (à vérifier et sourcer avant de l’utiliser).

[Association of Black Women Historians](https://abwh.org) • [Fiche du film (IMDb)](https://www.imdb.com/title/tt1454029/)

---

© 2026 Jazlin Duncan
"""


static_md_bibliographie = """
# Bibliographie

*Références – Mémoire de Master, UBO*

## Corpus principal

- Stockett, Kathryn. *The Help*. Amy Einhorn Books, 2009.
- Taylor, Tate (réal.). *The Help*. 2011.

## Ressources complémentaires

- Association of Black Women Historians (2011).
  Déclaration sur le film *The Help*.
- Jim Crow Museum.
- National Association for the Advancement of Colored People (NAACP).

## Ressources en ligne

- [Association of Black Women Historians](https://abwh.org/)
- [Jim Crow Museum](https://www.ferris.edu/jimcrow/)
- [NAACP](https://naacp.org/)
- [The Help – IMDb](https://www.imdb.com/title/tt1454029/)

---

© 2026 Jazlin Duncan
"""



def contact(name, email, message):
    # Ensure the 'users' directory exists
    os.makedirs("users", exist_ok=True)
        # Vérifier si un utilisateur existe déjà
    cleaned_input_name = name.strip().lower()

    for filename in os.listdir("users"):
        if filename.endswith(".json"):
            filepath = os.path.join("users", filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    existing_data = json.load(f)
                    if existing_data.get("name", "").strip().lower() == cleaned_input_name:
                        raise gr.Error(f"Erreur : un utilisateur nommé '{name}' existe déjà !")
            except Exception as e:
                if isinstance(e, gr.Error):
                    raise e
                continue

    # Create a unique identifier
    timestamp = int(time.time())
    safe_name = "".join([c for c in name if c.isalnum()]).lower() or "user"
    unique_id = f"{safe_name}_{timestamp}"

    user_data = {
        "name": name,
        "email": email,
        "message": message
    }

    json_path = os.path.join("users", f"{unique_id}.json")

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(user_data, f, indent=4, ensure_ascii=False)

    return f"Merci {name} pour votre message ! Vos informations ont été enregistrées."


with gr.Blocks() as demo:
    with gr.Tabs() as tabs:

        with gr.Tab("Accueil", id="accueil_tab"):
            gr.Markdown(static_md_content)

        with gr.Tab("Contexte", id="contexte_tab"):
            gr.Markdown(static_md_contexte)

        with gr.Tab("Personnages", id="personnages_tab"):
            gr.Markdown(static_md_personnages)
 
        with gr.Tab("Thèmes", id="themes_tab"):
            gr.Markdown(static_md_themes)
 
        with gr.Tab("Réception", id="reception_tab"):
            gr.Markdown(static_md_reception)
       
        with gr.Tab("Bibliographie", id="bibliographie_tab"):
            gr.Markdown(static_md_bibliographie)


       
        with gr.Tab("Contact", id="contact_tab"):
            gr.Markdown("# Contact")
            gr.Markdown("Pour toute question concernant mon mémoire, utilisez ce formulaire.")

            name = gr.Textbox(label="Nom")
            email = gr.Textbox(label="Adresse e-mail")
            message = gr.Textbox(label="Message", lines=5)

            submit = gr.Button("Envoyer")
            output = gr.Textbox(label="Confirmation")

            submit.click(
                fn=contact,
                inputs=[name, email, message],
                outputs=output
            )

            gr.Markdown("© 2026 Jazlin Duncan")


demo.launch(
    share=True,
    theme=gr.themes.Soft(
        primary_hue="purple",
        secondary_hue="rose"
    )
)
