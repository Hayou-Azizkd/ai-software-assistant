# PoC #4: Génération du Pipeline de Déploiement

## Objectif

Démontrer l'automatisation fonctionnelle du workflow DevOps.

## Comment exécuter

```bash
cd pocs/poc4_deployment
./run.sh
```

## Sortie attendue

- `output/Dockerfile` (optimisé, multi-étapes)
- `output/docker-compose.yml` (multi-services)
- `output/ci.yml` (pipeline GitHub Actions)
- `output/deployment_scripts/`

## Étapes de validation

1. Vérifier que tous les fichiers de config existent
2. Valider la syntaxe Docker : `cd output && docker-compose config`
3. Tester la construction : `cd output && docker-compose build`
4. Vérifier la syntaxe YAML du pipeline CI

## Dépannage

**Problème** : La construction Docker échoue

- Vérifier les erreurs de syntaxe dans le Dockerfile
- Vérifier que les images de base sont accessibles

**Problème** : Configuration Compose invalide

- Valider la syntaxe YAML
- Vérifier les définitions de services
