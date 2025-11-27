# PoC #1: Génération Automatisée des Exigences

## Objectif

Démontrer que l'agent Ingénieur des Exigences peut transformer une description brute de projet en documentation structurée des exigences.

## Comment exécuter

```bash
cd pocs/poc1_requirements
./run.sh
```

## Sortie attendue

Après exécution, vous devriez trouver :

- `output/requirements.md` - Document complet des exigences contenant :
  - 15+ Exigences Fonctionnelles
  - 8+ Exigences Non-Fonctionnelles
  - 10+ Cas d'Utilisation avec acteurs
  - Modèle de Domaine avec 8+ entités
  - Section d'Analyse des Risques

## Étapes de validation

1. Vérifier que `output/requirements.md` existe
2. Vérifier que toutes les sections requises sont présentes
3. Examiner les exigences pour leur clarté et complétude
4. Confirmer que les exigences correspondent au brief original

## Dépannage

**Problème** : Aucun fichier de sortie généré

- Vérifier que le fichier `.env` existe avec une OPENAI_API_KEY valide
- Vérifier que le fichier brief d'entrée existe à `input/brief.txt`

**Problème** : Les exigences semblent incomplètes

- Vérifier les logs dans le répertoire `logs/` pour les erreurs
- Vérifier que la clé API a suffisamment de crédits
- Essayer de relancer (les réponses du LLM peuvent varier)
