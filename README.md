# Système de résumé automatique d'articles en français

**Projet réalisé dans le cadre du cours de Traitement Automatique du Langage Naturel (TALN).**

**Auteurs :** Oueslati Chaima et Larnaout Hiba

---

# 1. Description du projet

## 1.1 Contexte

Avec l'augmentation du volume d'informations disponibles sur Internet, la lecture complète de nombreux articles devient parfois longue et difficile. Le résumé automatique constitue une solution permettant de réduire la quantité d'informations tout en conservant les idées principales d'un texte.

Ce projet porte sur la génération automatique de résumés d'articles de presse en français à l'aide d'un modèle de langage (LLM).

## 1.2 Objectif

L'objectif principal est de comparer différentes stratégies de génération de résumés en français et d'évaluer leur qualité à l'aide des métriques ROUGE.

Pour atteindre cet objectif, nous avons travaillé sur un ensemble de 200 articles français et utilisé le modèle `qwen2.5:1.5b` avec Ollama.

## 1.3 Problématique

Comment générer automatiquement des résumés pertinents d'articles en français, tout en conservant les informations essentielles du texte original ?

Nous cherchons également à déterminer quelle stratégie de génération et quelle température permettent d'obtenir les meilleurs résultats selon les métriques ROUGE.

---

# 2. Travail réalisé

## 2.1 Préparation du jeu de données

Nous avons utilisé le jeu de données **MLSUM (Multilingual Summarization)**, disponible sur Hugging Face, à partir de sa version française.

Un échantillon de 200 articles du journal *Le Monde* a été sélectionné pour réaliser les expérimentations.

Le fichier `mlsum_fr_200.csv` contient notamment les informations suivantes :

- `text` : texte original de l'article.
- `summary` : résumé de référence.
- `topic` : sujet de l'article.
- `url` : lien vers l'article.
- `title` : titre de l'article.
- `date` : date de publication.

Un fichier complémentaire `dataset_avec_reference.csv` a également été préparé. Il contient une référence extractive construite à partir des trois premières phrases de chaque article.

## 2.2 Environnement et outils utilisés

Les outils et technologies utilisés dans le projet sont :

| Outil / Technologie | Utilisation |
|---|---|
| Python 3.12 | Langage de programmation |
| Ollama | Exécution locale du modèle de langage |
| Qwen 2.5 (1.5B) | Génération automatique des résumés |
| Pandas | Manipulation et traitement des données |
| Hugging Face Datasets | Chargement du jeu de données MLSUM |
| ROUGE | Évaluation automatique des résumés |
| Matplotlib | Création des graphiques |
| NLTK | Traitement du texte |
| Excel / CSV | Consultation et vérification des résultats |

## 2.3 Modèle de langage

Nous avons utilisé le modèle `qwen2.5:1.5b`, exécuté localement à l'aide d'Ollama.

Ce choix permet de générer des résumés sans dépendre d'une API externe.

## 2.4 Méthodes de génération

Trois stratégies de génération ont été étudiées :

**a. Zero-shot**

Le modèle reçoit directement l'article et une instruction lui demandant de produire un résumé en français, sans exemple préalable.

**b. Few-shot**

Le modèle reçoit deux exemples de résumés avant de traiter le nouvel article. Cette approche vise à mieux orienter le comportement du modèle.

**c. Contrainte de longueur**

Une consigne supplémentaire impose une longueur limitée au résumé afin d'obtenir un résultat plus court et plus concis.

## 2.5 Comparaison des températures

Nous avons également étudié l'influence du paramètre `temperature` sur la génération des résumés.

Deux valeurs ont été testées :

- **0.2 :** génération plus stable et moins aléatoire.
- **0.7 :** génération plus variée et plus flexible.

Cette comparaison permet d'observer l'influence de la température sur les résultats obtenus.

## 2.6 Évaluation automatique avec ROUGE

Pour comparer les résumés générés aux résumés de référence, nous avons utilisé trois métriques :

- **ROUGE-1 :** mesure le chevauchement des mots individuels.
- **ROUGE-2 :** mesure le chevauchement des groupes de deux mots consécutifs.
- **ROUGE-L :** mesure la plus longue sous-séquence commune entre les deux textes.

Les scores sont calculés sur les 200 articles.

## 2.7 Vérification humaine des résumés

En complément de l'évaluation automatique, nous avons réalisé une vérification humaine sur un échantillon de 20 articles.

Pour chaque article, les cinq résumés correspondant aux différentes expérimentations ont été examinés, soit 100 résumés au total.

L'objectif est de repérer les informations inventées par le modèle, également appelées hallucinations.

Une annotation manuelle a été utilisée :

- `0` : aucune information inventée détectée.
- `1` : présence d'au moins une information inventée.

Cette vérification permet de compléter les scores ROUGE par une observation qualitative des résumés.

---

# 3. Résultats obtenus

## 3.1 Comparaison des méthodes de génération

Les scores ROUGE moyens obtenus sur les 200 articles sont les suivants :

| Méthode | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---:|---:|---:|
| Zero-shot | 0.197981 | 0.071470 | 0.132791 |
| Few-shot | 0.194347 | 0.075941 | 0.135583 |
| Contrainte de longueur | **0.227957** | **0.081259** | **0.155675** |

### Analyse des résultats

La méthode avec contrainte de longueur obtient les meilleurs scores pour les trois métriques ROUGE.

Elle présente donc les meilleurs résultats selon notre évaluation automatique.

La méthode Few-shot obtient un score ROUGE-2 légèrement supérieur à celui de Zero-shot, tandis que Zero-shot obtient un meilleur ROUGE-1.

![Comparaison des scores ROUGE sur 200 articles](captures/graphique_rouge_200.png)

## 3.2 Comparaison des températures

Les résultats obtenus pour les deux températures sont :

| Température | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---:|---:|---:|
| 0.2 | **0.193724** | **0.071666** | **0.128558** |
| 0.7 | 0.182866 | 0.060866 | 0.118552 |

### Analyse des résultats

La température 0.2 obtient de meilleurs scores pour les trois métriques.

Dans notre expérimentation, une température plus faible permet donc d'obtenir de meilleurs résultats selon ROUGE.

![Comparaison des températures](captures/graphique_temperatures.png)

## 3.3 Exemples d'exécution

Les captures d'écran suivantes illustrent les principales étapes d'exécution du projet, depuis le lancement du modèle de langage jusqu'à la génération et à l'évaluation des résumés.


### a. Exécution du modèle avec Ollama

Cette capture présente le lancement du modèle `qwen2.5:1.5b` à l'aide d'Ollama ainsi qu'un exemple de résumé généré à partir d'un texte en français.

**Capture :** `ollama.png` !

![Exécution du modèle Ollama](captures/ollama.png)

### b. Génération automatique des résumés

Cette capture montre l'exécution du script `generation_200.py`, utilisé pour générer automatiquement les résumés des 200 articles selon les différentes méthodes étudiées. Les résultats sont enregistrés dans le fichier `resultats_200.csv`.

**Capture :** `generation.png`

![Génération automatique des résumés](captures/generation.png)

### c. Évaluation des résumés avec ROUGE

Cette capture présente l'exécution du script `evaluation_rouge.py`, qui calcule les scores moyens ROUGE-1, ROUGE-2 et ROUGE-L afin de comparer les performances des différentes méthodes de génération.

**Capture :** `evaluation.png`

![Évaluation des résumés avec ROUGE](captures/evaluation.png)

---

# 4. Difficultés rencontrées et solutions apportées

## 4.1 Problèmes de compatibilité des bibliothèques Python

Au début du projet, nous avons rencontré des erreurs lors de l'installation et de l'utilisation de certaines bibliothèques, notamment PyArrow et xxhash.

Ces problèmes étaient liés à l'environnement Python utilisé initialement (Python 3.14), qui présentait des difficultés de compatibilité avec certaines dépendances du projet.
**Solution apportée :**

Nous avons créé un nouvel environnement virtuel avec Python 3.12, puis installé les versions compatibles des bibliothèques nécessaires. Cette solution nous a permis de poursuivre le développement dans un environnement stable.

## 4.2 Chargement du jeu de données

Le chargement initial du jeu de données a présenté des difficultés liées à l'utilisation de certaines versions des bibliothèques et au format des données.

**Solution apportée :**

Nous avons utilisé la version Parquet du jeu de données MLSUM disponible sur Hugging Face, puis préparé un fichier CSV contenant les 200 articles sélectionnés. Cette préparation a facilité la manipulation des données avec Pandas.

## 4.3 Temps nécessaire à la génération des résumés

La génération des résumés avec un modèle exécuté localement nécessite un certain temps de traitement, particulièrement lorsque plusieurs méthodes sont comparées sur 200 articles.

**Solution apportée :**

Nous avons organisé la génération des résultats dans des fichiers CSV et utilisé un mécanisme permettant de détecter les articles déjà traités afin d'éviter de recommencer inutilement les calculs.

## 4.4 Interprétation des résultats ROUGE

Les scores ROUGE ne permettent pas de mesurer parfaitement la qualité sémantique d'un résumé. Un résumé peut être pertinent tout en utilisant des formulations différentes de celles du résumé de référence.

**Solution apportée :**

Nous avons complété l'évaluation automatique par une vérification humaine sur un échantillon de 20 articles afin d'examiner la présence éventuelle d'informations inventées.

---

# 5. Limites du projet

Malgré les résultats obtenus, certaines limites doivent être prises en considération :

- Le jeu de données utilisé est limité à un échantillon de 200 articles.
- Le projet repose sur un seul modèle de langage, Qwen 2.5 (1.5B).
- Les scores ROUGE évaluent principalement le chevauchement lexical et ne reflètent pas entièrement la qualité sémantique des résumés.
- La vérification humaine porte uniquement sur un échantillon de 20 articles.
- Les résultats peuvent varier selon les paramètres de génération utilisés.

---

# 6. Conclusion et perspectives

Ce projet nous a permis de mettre en place un système de résumé automatique d'articles en français à l'aide d'un modèle de langage exécuté localement.

Nous avons comparé trois stratégies de génération et étudié l'influence de deux valeurs de température. Les résultats obtenus montrent que la méthode avec contrainte de longueur présente les meilleurs scores ROUGE parmi les méthodes testées.

Nous avons également complété l'évaluation automatique par une vérification humaine afin de mieux examiner la qualité des résumés.

Comme perspectives, nous envisageons :

- Tester d'autres modèles de langage.
- Augmenter la taille du jeu de données.
- Améliorer les consignes de génération.
- Utiliser d'autres métriques d'évaluation.
- Approfondir la vérification de la cohérence et de la fidélité des résumés.

---

# 7. Organisation du projet

Les principaux fichiers utilisés dans le projet sont :

| Fichier | Description |
|---|---|
| `mlsum_fr_200.csv` | Jeu de données contenant les 200 articles |
| `dataset_avec_reference.csv` | Jeu de données avec références extractives |
| `generation_200.py` | Génération des résumés |
| `evaluation_rouge.py` | Calcul des scores ROUGE |
| `comparaison_temperatures.py` | Comparaison des températures |
| `verification_20_articles.py` | Préparation de la vérification humaine |
| `resultats_200.csv` | Résultats de génération |
| `resultats_200_propres.csv` | Résultats nettoyés utilisés pour l'évaluation |
| `resultats_temperatures.csv` | Résultats de la comparaison des températures |
| `graphique_rouge_200.png` | Graphique des scores ROUGE |
| `graphique_temperatures.png` | Graphique de comparaison des températures |

## 7.1 Organisation des captures d'écran

Les captures d'écran et les graphiques du projet sont regroupés dans le dossier `captures/`.

| Fichier | Description |
|---|---|
| `ollama.png` | Exécution du modèle Ollama |
| `generation.png` | Génération automatique des résumés |
| `evaluation.png` | Évaluation avec les métriques ROUGE |
| `graphique_rouge_200.png` | Comparaison des méthodes de génération |
| `graphique_temperatures.png` | Comparaison des températures |

---

# 8. Auteurs et dépôt GitHub

**Auteurs :**
- Oueslati Chaima
- Larnaout Hiba

