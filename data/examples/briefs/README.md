# Exemples de Briefs de Projet

Ce dossier contient des exemples de briefs de projet pour démontrer la nature **indépendante du domaine** de notre Système Multi-Agents IA.

## Briefs Disponibles

| Brief                       | Domaine      | Entités Clés                      |
| --------------------------- | ------------ | --------------------------------- |
| `hospital_management.txt`   | Healthcare   | Patient, Doctor, Appointment, EMR |
| `school_management.txt`     | Education    | Student, Teacher, Course, Grade   |
| `ecommerce_platform.txt`    | Retail       | Product, Order, Customer, Payment |
| `restaurant_management.txt` | Food Service | Menu, Order, Table, Kitchen       |
| `hotel_booking.txt`         | Hospitality  | Room, Reservation, Guest, Booking |
| `project_management.txt`    | Business     | Project, Task, Team, Sprint       |

## Comment tester

### Tester avec n'importe quel brief :

```bash
# Copier un brief dans le dossier input
cp data/examples/briefs/hospital_management.txt pocs/poc5_end_to_end/input/brief.txt

# Exécuter le workflow complet
cd pocs/poc5_end_to_end
./run.sh

# Vérifier la sortie générée
tree output/
cat output/requirements.md
ls output/src/
```

### Script de Test Rapide :

```bash
# Utiliser le script de test
./test_different_domains.sh hospital
./test_different_domains.sh school
./test_different_domains.sh ecommerce
```

## Ce que cela démontre

1. **Indépendance du Domaine :** Les mêmes agents IA fonctionnent pour N'IMPORTE QUEL domaine logiciel
2. **Compréhension du Contexte :** Le LLM extrait les entités appropriées de chaque brief
3. **Architecture Flexible :** La structure du code généré s'adapte au domaine
4. **Applicabilité Réelle :** Le système peut être utilisé pour de vrais projets

## Pour la Présentation

During your demo, you can:

1. Show the Digital Library output (prepared)
2. Switch to Hospital Management brief
3. Run the workflow live (or show video)
4. Show completely different generated code!

**This proves your system is intelligent, not hardcoded!** 🎯
