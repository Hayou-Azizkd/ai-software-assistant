# PoC #5: Workflow Complet de Bout en Bout

## Objectif

Démontrer la collaboration autonome complète des agents, du brief de projet au projet complet.

## Comment exécuter

```bash
cd pocs/poc5_end_to_end
./run.sh
```

## Sortie attendue

Répertoire de projet complet contenant :

- `output/requirements.md`
- `output/architecture.md`
- `output/src/` (code et tests)
- `output/deployment/` (configurations Docker)
- `output/README.md` (aperçu du projet)

## Critères de succès

- Le workflow complet s'exécute sans intervention manuelle
- Chaque sortie d'étape passe la validation
- Les artefacts finaux sont prêts pour la production
- Temps d'exécution de bout en bout < 10 minutes

## Étapes de validation

1. Vérifier que tous les fichiers de sortie existent
2. Vérifier la complétude des exigences
3. Valider que les diagrammes d'architecture s'affichent
4. Tester la syntaxe du code
5. Valider les configurations Docker

## Dépannage

**Problème** : Le workflow s'arrête en cours d'exécution

- Vérifier les logs pour les erreurs spécifiques des agents
- Vérifier que les crédits API sont suffisants
- Vérifier la qualité des sorties intermédiaires

**Problème** : Prend plus de 10 minutes

- C'est acceptable pour les projets complexes
- Vérifier la latence réseau vers l'API OpenAI
- Envisager d'utiliser GPT-3.5 pour plus de rapidité
