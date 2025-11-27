# PoC #3: Génération Automatisée de Code et Tests

## Objectif

Prouver que l'architecture peut être matérialisée en code Python exécutable avec tests.

## Comment exécuter

```bash
cd pocs/poc3_code_generation
./run.sh
```

## Sortie attendue

- Répertoire `output/src/` avec :
  - Modules Python pour chaque composant
  - 2-3 implémentations complètement fonctionnelles
  - Tests unitaires dans le répertoire `tests/`
  - `requirements.txt` pour les dépendances

## Étapes de validation

1. Vérifier que le code existe dans `output/src/`
2. Valider la syntaxe Python : `python -m py_compile output/src/*.py`
3. Exécuter les tests : `cd output && pytest tests/ -v`
4. Vérifier la qualité du code : `pylint output/src/`

## Dépannage

**Problème** : Le code a des erreurs de syntaxe

- Vérifier les logs pour les erreurs de génération
- Examiner l'entrée architecture pour plus de clarté

**Problème** : Les tests échouent

- C'est attendu pour du code squelette
- Vérifier que la structure des tests est correcte
