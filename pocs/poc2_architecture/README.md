# PoC #2: Génération Automatisée de l'Architecture

## Objectif

Montrer que l'agent Architecture peut traduire les exigences en une architecture technique valide avec diagrammes.

## Comment exécuter

```bash
cd pocs/poc2_architecture
./run.sh
```

## Sortie attendue

- `output/architecture.md` contenant :
  - Diagramme de Composants (syntaxe Mermaid)
  - 6+ composants système majeurs
  - Diagrammes de flux de données
  - Spécifications d'API RESTful
  - Schéma de base de données (diagramme ER)
  - Stack technologique avec justification

## Étapes de validation

1. Vérifier que `output/architecture.md` existe
2. Vérifier que les diagrammes Mermaid s'affichent correctement
3. Confirmer que l'architecture répond à toutes les exigences
4. Valider qu'il n'y a pas de dépendances circulaires

## Dépannage

**Problème** : Les diagrammes ne s'affichent pas

- Copier le code du diagramme sur https://mermaid.live/ pour tester
- Vérifier les erreurs de syntaxe dans le code Mermaid

**Problème** : Sections d'architecture manquantes

- Consulter les logs pour les erreurs API
- S'assurer que l'entrée des exigences est complète
