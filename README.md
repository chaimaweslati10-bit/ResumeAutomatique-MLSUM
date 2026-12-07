# Résumé automatique d’articles en français

**Projet de mini-projet en Intelligence Artificielle – TALN**

**Réalisé par :**
- Oueslati Chaima
- Larnaout Hiba

**Dépôt GitHub :**  
https://github.com/chaimaweslati10-bit/ResumeAutomatique-MLSUM

---

# 1. Description du projet

## 1.1 Contexte

Avec l'augmentation du volume d'informations publiées quotidiennement sur Internet, la lecture complète de chaque article devient parfois longue et difficile. Le résumé automatique constitue une solution permettant d'extraire les informations essentielles d'un document tout en conservant son sens général.

Ce projet s'inscrit dans le domaine du **Traitement Automatique du Langage Naturel (TALN)** et vise à utiliser un modèle de langage pour générer automatiquement des résumés d'articles de presse en français.

## 1.2 Objectif

L'objectif principal est de développer un système de résumé automatique d'articles en français en utilisant un modèle de langage local.

Le projet consiste à :
- Préparer et analyser un dataset d'articles en français.
- Générer des résumés à l'aide du modèle Qwen 2.5.
- Comparer plusieurs stratégies de génération.
- Étudier l'influence de la température sur les résultats.
- Évaluer automatiquement les résumés avec les métriques ROUGE.
- Effectuer une vérification humaine sur un échantillon de résumés.

## 1.3 Problématique

Comment générer automatiquement des résumés pertinents et cohérents d'articles de presse en français, tout en conservant les informations essentielles du texte original ?

---

# 2. Travail réalisé

Les principales tâches effectuées dans ce projet sont :

1. Récupération et préparation du dataset MLSUM.
2. Sélection de 200 articles en français.
3. Nettoyage et analyse des données.
4. Génération automatique des résumés avec Qwen 2.5.
5. Comparaison de trois stratégies de génération :
   - Zero-shot
   - Few-shot
   - Contrainte de longueur
6. Comparaison de deux valeurs de température : 0.2 et 0.7.
7. Évaluation des résultats avec ROUGE-1, ROUGE-2 et ROUGE-L.
8. Vérification humaine d'un échantillon de résumés.
9. Génération de graphiques pour visualiser les résultats.

---

# 3. Partie Intelligence Artificielle

## 3.1 Modèle utilisé

Le modèle utilisé est **Qwen 2.5 (1.5B)**, exécuté localement à l'aide de la plateforme **Ollama**.

Qwen 2.5 est un modèle de langage pré-entraîné capable de comprendre et de générer du texte. Dans notre projet, il est utilisé pour produire des résumés en français à partir des articles fournis en entrée.

Le modèle fonctionne localement, sans nécessiter l'utilisation d'une API externe.

## 3.2 Algorithme et stratégies de génération

Le projet repose sur la génération de texte par un modèle de langage pré-entraîné. Trois stratégies de prompting ont été comparées.

### a. Zero-shot

Le modèle reçoit directement l'article avec une instruction lui demandant de produire un résumé en français, sans exemple préalable.

### b. Few-shot

Le modèle reçoit deux exemples de résumés avant de traiter le nouvel article. Ces exemples lui permettent de mieux comprendre le format et le style de résumé attendu.

### c. Contrainte de longueur

Une instruction supplémentaire est donnée au modèle afin de contrôler la longueur du résumé généré.

L'objectif est d'obtenir un résumé plus court et plus proche de la longueur attendue.

## 3.3 Influence de la température

La température est un paramètre qui influence la génération du texte.

Deux valeurs ont été testées :

- **Température = 0.2 :** génération plus contrôlée et moins aléatoire.
- **Température = 0.7 :** génération plus variée et plus créative.

Cette comparaison permet d'étudier l'influence de la température sur la qualité des résumés.

## 3.4 Méthode d'entraînement

Le modèle Qwen 2.5 utilisé dans ce projet est un modèle déjà pré-entraîné.

**Aucun entraînement supplémentaire ni fine-tuning n'a été réalisé sur notre dataset.**

Notre travail consiste à exploiter ce modèle pré-entraîné en utilisant différentes stratégies de prompting et à comparer les résultats obtenus.

Il s'agit donc d'une expérimentation basée sur l'inférence d'un modèle de langage.

---

# 4. Dataset et préparation des données

## 4.1 Source du dataset

Le dataset utilisé est **MLSUM (Multilingual Summarization Dataset)**.

Il est accessible sur la plateforme Hugging Face :

https://huggingface.co/datasets/mteb/mlsum

Nous avons utilisé la partie française du dataset, contenant des articles issus du journal *Le Monde*.

Les données ont été récupérées au format Parquet puis exportées au format CSV pour faciliter leur manipulation.

## 4.2 Taille et répartition des données

Pour notre expérimentation, nous avons sélectionné un échantillon de **200 articles en français**.

Le fichier principal utilisé est :

`mlsum_fr_200.csv`

Il contient les colonnes suivantes :

| Colonne | Description |
|---|---|
| text | Texte original de l'article |
| summary | Résumé de référence |
| topic | Sujet de l'article |
| url | Adresse de l'article |
| title | Titre de l'article |
| date | Date de publication |

Les 200 articles constituent l'ensemble expérimental utilisé pour la génération et l'évaluation.

Il ne s'agit pas d'une séparation classique entre données d'entraînement et de test, puisque nous n'avons pas entraîné le modèle.

## 4.3 Prétraitement des données

Les étapes de préparation sont les suivantes :

1. Chargement du dataset MLSUM.
2. Sélection de la partie française.
3. Extraction de 200 articles.
4. Conservation des colonnes nécessaires.
5. Vérification des valeurs manquantes.
6. Vérification des doublons.
7. Préparation des fichiers CSV pour la génération et l'évaluation.

Le dataset préparé contient 200 articles, sans valeurs manquantes et sans doublons.

Nous avons également créé un fichier contenant une référence extractive, construite à partir des trois premières phrases de chaque article, afin de disposer d'une référence supplémentaire pour certaines expérimentations.

## 4.4 Statistiques descriptives

L'analyse du dataset donne les résultats suivants :

| Indicateur | Résultat |
|---|---:|
| Nombre d'articles | 200 |
| Longueur moyenne des articles | 3893.78 caractères |
| Longueur moyenne des résumés | 163.65 caractères |
| Taux moyen de compression | 4.2 % |
| Valeurs manquantes | 0 |
| Doublons | 0 |

---

# 5. Technologies et bibliothèques utilisées

## 5.1 Environnement de développement

| Technologie | Utilisation |
|---|---|
| Python 3.12 | Langage de programmation |
| Visual Studio Code | Environnement de développement |
| Ollama | Exécution locale du modèle |
| Qwen 2.5 (1.5B) | Génération automatique des résumés |
| Git et GitHub | Gestion et partage du projet |

## 5.2 Bibliothèques Python

| Bibliothèque | Rôle |
|---|---|
| pandas | Manipulation et analyse des données |
| datasets | Chargement du dataset MLSUM |
| pyarrow | Lecture des fichiers Parquet |
| matplotlib | Création des graphiques |
| rouge-score | Calcul des métriques ROUGE |
| nltk | Traitement du texte et segmentation des phrases |
| streamlit | Interface de présentation du projet, si utilisée |
| xxhash | Utilitaire de hachage utilisé dans l'environnement |

---

# 6. Protocole expérimental et tests

## 6.1 Protocole de génération

Les 200 articles sont utilisés comme entrées du modèle Qwen 2.5.

Pour chaque article, le modèle génère des résumés selon les trois stratégies étudiées :

- Zero-shot
- Few-shot
- Contrainte de longueur

Les résumés générés sont ensuite enregistrés dans des fichiers CSV afin de permettre leur comparaison.

## 6.2 Protocole de comparaison des températures

Une deuxième expérimentation est réalisée en utilisant deux températures :

- 0.2
- 0.7

Les résultats obtenus sont enregistrés puis comparés à l'aide des métriques ROUGE.

## 6.3 Vérification humaine

En complément de l'évaluation automatique, une vérification humaine a été réalisée sur un échantillon de **20 articles**.

Pour chaque article, cinq résumés ont été examinés, soit un total de **100 résumés**.

Cette vérification vise à identifier les informations inventées ou incorrectes dans les résumés générés.

Une annotation manuelle a été utilisée :
- 0 : aucune information inventée détectée.
- 1 : présence d'au moins une information inventée ou incorrecte.

Cette étape permet de compléter les résultats automatiques par une analyse qualitative.

---

# 7. Métriques d'évaluation

Pour mesurer la qualité des résumés générés, nous avons utilisé les métriques ROUGE.

## 7.1 ROUGE-1

Mesure le chevauchement des mots (unigrammes) entre le résumé généré et le résumé de référence.

## 7.2 ROUGE-2

Mesure le chevauchement des paires de mots consécutifs (bigrammes).

## 7.3 ROUGE-L

Mesure la plus longue sous-séquence commune entre le résumé généré et le résumé de référence.

Les scores sont compris entre 0 et 1. Plus le score est élevé, plus le chevauchement entre le résumé généré et la référence est important.

---

# 8. Résultats obtenus

## 8.1 Comparaison des stratégies de génération

Les scores moyens obtenus sur les 200 articles sont :

| Méthode | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---:|---:|---:|
| Zero-shot | 0.197981 | 0.071470 | 0.132791 |
| Few-shot | 0.194347 | 0.075941 | 0.135583 |
| Contrainte de longueur | **0.227957** | **0.081259** | **0.155675** |

La méthode avec contrainte de longueur obtient les meilleurs scores sur les trois métriques ROUGE.

Cela montre que l'ajout d'une instruction concernant la longueur du résumé a amélioré les résultats de notre expérimentation.

## 8.2 Graphique de comparaison ROUGE

Le graphique permet de comparer les performances des trois méthodes de génération.

![Comparaison ROUGE](captures/graphique_rouge_200.png)

## 8.3 Comparaison des températures

Les résultats obtenus pour les deux températures sont :

| Température | ROUGE-1 | ROUGE-2 | ROUGE-L |
|---|---:|---:|---:|
| 0.2 | **0.193724** | **0.071666** | **0.128558** |
| 0.7 | 0.182866 | 0.060866 | 0.118552 |

La température 0.2 obtient les meilleurs scores sur les trois métriques.

Dans notre expérimentation, une température plus faible a donc permis d'obtenir des résumés présentant un meilleur chevauchement avec les résumés de référence.

## 8.4 Graphique de comparaison des températures

Le graphique permet de visualiser l'influence de la température sur les performances du modèle.

![Comparaison des températures](captures/graphique_temperatures.png)

## 8.5 Exemples d'exécution

### a. Génération avec Ollama

Cette capture montre l'utilisation du modèle Qwen 2.5 avec Ollama pour générer un résumé en français.

![Génération avec Ollama](captures/generation.png)

### b. Évaluation des résultats

Cette capture présente l'exécution de l'évaluation des résumés à l'aide des métriques ROUGE.

![Évaluation ROUGE](captures/evaluation.png)

---

# 9. Difficultés rencontrées et solutions apportées

Durant la réalisation du projet, plusieurs difficultés ont été rencontrées.

| Difficulté | Solution apportée |
|---|---|
| Chargement du dataset MLSUM | Utilisation des fichiers Parquet et de la bibliothèque pyarrow |
| Problèmes de compatibilité avec certaines versions de Python | Utilisation de Python 3.12 dans un environnement virtuel |
| Installation et configuration du modèle local | Utilisation d'Ollama avec Qwen 2.5 |
| Temps nécessaire pour générer les résumés | Enregistrement progressif des résultats dans des fichiers CSV |
| Évaluation de la qualité des résumés | Utilisation des métriques ROUGE et d'une vérification humaine |
| Présence possible d'informations incorrectes dans les résumés | Vérification manuelle d'un échantillon de résumés |

---

# 10. Limites du projet

Malgré les résultats obtenus, certaines limites doivent être prises en considération :

- Le dataset est limité à un échantillon de 200 articles.
- Le modèle utilisé est un modèle de petite taille (1.5B paramètres).
- Aucun fine-tuning n'a été réalisé sur les données MLSUM.
- Les résultats peuvent varier selon le contenu des articles et les paramètres de génération.
- Les métriques ROUGE mesurent principalement le chevauchement lexical avec les références. Elles ne permettent pas de vérifier complètement la cohérence, la fidélité au texte source ou la qualité sémantique du résumé.
- Un résumé peut obtenir un score ROUGE faible tout en restant pertinent, ou obtenir un score élevé sans être totalement fidèle à l'article.
- La vérification humaine a été réalisée sur un échantillon limité de 20 articles.

---

# 11. Répartition du travail

Le projet a été réalisé en collaboration par les deux membres du groupe.

Les différentes étapes ont été effectuées conjointement : recherche documentaire, préparation du dataset, implémentation des méthodes de génération, expérimentation avec Qwen 2.5, évaluation des résultats, analyse des graphiques et rédaction de la documentation.

---

# 12. Conclusion

Ce projet nous a permis de mettre en pratique plusieurs notions liées à l'intelligence artificielle et au traitement automatique du langage naturel.

Nous avons exploité un modèle de langage pré-entraîné, Qwen 2.5, pour générer automatiquement des résumés d'articles de presse en français.

La comparaison des trois stratégies de génération a montré que la méthode avec contrainte de longueur obtient les meilleurs scores ROUGE. L'expérimentation sur les températures a également montré que la valeur 0.2 donne de meilleurs résultats que 0.7 dans notre cas.

Enfin, la vérification humaine a permis de compléter l'évaluation automatique et de mettre en évidence l'importance de contrôler la fidélité des informations générées.

Ce travail constitue une première expérimentation de résumé automatique en français et peut être amélioré en utilisant un dataset plus important, des modèles plus performants et des méthodes d'évaluation complémentaires.

---

**Réalisé par : Oueslati Chaima et Larnaout Hiba**