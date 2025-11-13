# Workflow de Test Salesforce avec Validation IA

## Vue d'ensemble

Ce workflow automatise les tests de données Salesforce en utilisant l'intelligence artificielle LocalAI pour valider les informations et détecter automatiquement les anomalies nécessitant une intervention humaine.

## Fonctionnalités

✅ **Récupération automatique** des contacts Salesforce
✅ **Capture d'écran** des pages Salesforce (optionnel)
✅ **Validation intelligente** par IA (LocalAI)
✅ **Détection d'anomalies** automatique
✅ **Alertes email** en cas de problème
✅ **Logs complets** de toutes les validations
✅ **Déclenchement manuel ou automatique** (planifié)

## Architecture du Workflow

```
┌─────────────────┐
│  Trigger        │ ──┐
│  (Schedule/     │   │
│   Webhook)      │   │
└─────────────────┘   │
                      ▼
┌─────────────────────────────────┐
│  Query Salesforce Contacts      │
│  (Récupère les contacts)        │
└─────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────┐
│  Capture Screenshot             │
│  (Optionnel - capture d'écran)  │
└─────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────┐
│  Prepare AI Context             │
│  (Prépare données pour l'IA)    │
└─────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────┐
│  AI Validation with LocalAI     │
│  (Analyse intelligente)         │
└─────────────────────────────────┘
                      │
                      ▼
┌─────────────────────────────────┐
│  Extract AI Decision            │
│  (Extrait le verdict)           │
└─────────────────────────────────┘
                      │
                      ▼
            ┌─────────────┐
            │ Check Valid │
            └─────────────┘
              │         │
       VALIDE │         │ INVALIDE
              ▼         ▼
    ┌────────────┐  ┌──────────────┐
    │ Log Success│  │ Send Alert   │
    └────────────┘  │ Email        │
                    └──────────────┘
                          │
                          ▼
                    ┌──────────────┐
                    │ Log Alert    │
                    └──────────────┘
```

## Prérequis

### 1. Compte Salesforce
- Accès API Salesforce activé
- Credentials OAuth2 Salesforce

### 2. Services n8n + LocalAI
- Docker Compose en cours d'exécution
- LocalAI avec modèle `mistral-7b-instruct` installé
- n8n accessible sur http://localhost:5678

### 3. Configuration Email (pour les alertes)
- Serveur SMTP configuré
- Credentials SMTP dans n8n

## Installation et Configuration

### Étape 1 : Importer le Workflow

1. Ouvrez n8n dans votre navigateur : http://localhost:5678
2. Cliquez sur **"Workflows"** dans le menu
3. Cliquez sur **"Import from File"**
4. Sélectionnez le fichier `salesforce-ai-testing-workflow.json`
5. Le workflow sera importé avec tous ses nœuds

### Étape 2 : Configurer les Credentials Salesforce

1. Cliquez sur le nœud **"Query Salesforce Contacts"**
2. Dans le panneau de droite, cliquez sur **"Credential to connect with"**
3. Cliquez sur **"Create New"**
4. Sélectionnez **"Salesforce OAuth2 API"**
5. Remplissez les informations :
   - **Environment** : Production ou Sandbox
   - **Client ID** : Votre Consumer Key Salesforce
   - **Client Secret** : Votre Consumer Secret Salesforce
   - **Access Token URL** : `https://login.salesforce.com/services/oauth2/token` (ou `https://test.salesforce.com/...` pour sandbox)
6. Cliquez sur **"Connect my account"** et autorisez l'accès
7. Sauvegardez les credentials

#### Comment obtenir vos credentials Salesforce :

1. Connectez-vous à Salesforce
2. Allez dans **Setup** > **App Manager**
3. Cliquez sur **"New Connected App"**
4. Remplissez :
   - **Connected App Name** : "n8n Integration"
   - **API Name** : "n8n_integration"
   - **Contact Email** : votre email
5. Cochez **"Enable OAuth Settings"**
6. **Callback URL** : `http://localhost:5678/rest/oauth2-credential/callback`
7. **Selected OAuth Scopes** :
   - Full access (full)
   - Perform requests on your behalf at any time (refresh_token, offline_access)
   - Access and manage your data (api)
8. Sauvegardez et récupérez le **Consumer Key** et **Consumer Secret**

### Étape 3 : Configurer les Credentials SMTP (pour alertes email)

1. Cliquez sur le nœud **"Send Alert Email"**
2. Cliquez sur **"Credential to connect with"**
3. Créez un nouveau credential **"SMTP"**
4. Remplissez :
   - **Host** : smtp.gmail.com (ou votre serveur SMTP)
   - **Port** : 587 (TLS) ou 465 (SSL)
   - **User** : votre adresse email
   - **Password** : mot de passe d'application
   - **SSL/TLS** : Activé

**Pour Gmail** :
- Activez la validation en 2 étapes
- Créez un mot de passe d'application : https://myaccount.google.com/apppasswords
- Utilisez ce mot de passe dans n8n

5. **IMPORTANT** : Modifiez les adresses email dans le nœud :
   - **From** : votre adresse email d'envoi
   - **To** : adresse(s) email qui recevront les alertes

### Étape 4 : Personnaliser la Requête Salesforce

Le workflow est configuré pour récupérer les contacts créés aujourd'hui. Vous pouvez modifier la requête SOQL :

```sql
-- Requête par défaut
SELECT Id, Name, Email, Phone, CreatedDate
FROM Contact
WHERE CreatedDate = TODAY
LIMIT 10

-- Exemples d'autres requêtes possibles :

-- Tous les comptes modifiés cette semaine
SELECT Id, Name, Industry, AnnualRevenue, LastModifiedDate
FROM Account
WHERE LastModifiedDate = THIS_WEEK

-- Opportunités en cours
SELECT Id, Name, Amount, StageName, CloseDate
FROM Opportunity
WHERE IsClosed = false

-- Leads non qualifiés
SELECT Id, Name, Email, Status, Company
FROM Lead
WHERE Status = 'Open - Not Contacted'
```

### Étape 5 : Configurer le Déclencheur

Le workflow propose deux modes de déclenchement :

#### Option A : Déclenchement Automatique (Planifié)

Le nœud **"Schedule Trigger"** est configuré pour s'exécuter **toutes les 6 heures**.

Pour modifier la fréquence :
1. Cliquez sur **"Schedule Trigger"**
2. Modifiez l'intervalle :
   - **Toutes les heures** : 1 hour
   - **Toutes les 4 heures** : 4 hours
   - **Une fois par jour** : 1 day à une heure précise
   - **Tous les lundis** : Weekly > Monday

#### Option B : Déclenchement Manuel (Webhook)

Le nœud **"Manual Webhook Trigger"** permet de lancer le test manuellement.

1. Activez le workflow
2. Copiez l'URL du webhook (affichée dans le nœud)
3. Lancez un test avec :

```bash
curl -X POST http://localhost:5678/webhook/salesforce-validation-manual
```

Ou via un navigateur, Postman, etc.

### Étape 6 : Configurer l'IA Validation

Le nœud **"AI Validation with LocalAI"** est configuré pour utiliser `mistral-7b-instruct`.

**Critères de validation actuels** :
- Email valide et au bon format
- Téléphone présent et au bon format
- Toutes les informations requises renseignées
- Pas de données suspectes ou incohérentes

**Pour personnaliser les critères** :
1. Cliquez sur **"Prepare AI Context"**
2. Modifiez le champ `test_context`
3. Ajoutez vos propres règles de validation

Exemple de critères personnalisés :
```
Vérifie que:
1. Le montant de l'opportunité est > 1000€
2. La date de clôture est dans les 90 prochains jours
3. Un compte parent est associé
4. Le stage est cohérent avec la date de clôture
5. Aucun champ critique n'est vide
```

### Étape 7 : Tester le Workflow

1. **Sauvegardez** le workflow
2. **Activez** le workflow (toggle en haut à droite)
3. **Lancez un test manuel** :
   - Cliquez sur **"Execute Workflow"** en haut
   - Vérifiez l'exécution de chaque nœud
4. **Vérifiez les résultats** :
   - Consultez les logs dans chaque nœud
   - Vérifiez la réception d'emails (si des anomalies sont détectées)

## Utilisation

### Déclenchement Automatique

Une fois activé, le workflow s'exécute automatiquement selon la planification configurée.

### Déclenchement Manuel via Webhook

```bash
# Test simple
curl -X POST http://localhost:5678/webhook/salesforce-validation-manual

# Avec payload personnalisé (optionnel)
curl -X POST http://localhost:5678/webhook/salesforce-validation-manual \
  -H "Content-Type: application/json" \
  -d '{
    "soql": "SELECT Id, Name FROM Contact WHERE Email != null LIMIT 5"
  }'
```

### Monitoring des Résultats

#### Via les Logs n8n

1. Allez dans **"Executions"** dans n8n
2. Consultez l'historique des exécutions
3. Cliquez sur une exécution pour voir les détails

#### Via Email

Vous recevrez un email uniquement quand l'IA détecte un problème :

**Sujet** : 🚨 Intervention requise - Contact Salesforce invalide

**Contenu** :
- Informations du contact
- Raison de l'alerte (selon l'IA)
- Lien direct vers Salesforce

### Interpréter les Résultats de l'IA

L'IA répond de deux manières :

#### ✅ VALIDE
```
VALIDE
```
Toutes les données sont conformes, aucune intervention nécessaire.

#### ❌ INVALIDE
```
INVALIDE: L'email n'est pas au bon format (manque le domaine)
INVALIDE: Le téléphone est manquant alors qu'il est obligatoire
INVALIDE: Date de création incohérente (dans le futur)
```
Des problèmes ont été détectés, intervention humaine recommandée.

## Personnalisation Avancée

### Ajouter la Capture d'Écran Réelle

Le nœud **"Capture Screenshot"** est un placeholder. Pour l'activer :

#### Option 1 : Utiliser un Service de Screenshot

Remplacez le nœud par un appel à un service comme :
- **ScreenshotAPI** : https://screenshotapi.net/
- **ApiFlash** : https://apiflash.com/
- **UrlBox** : https://www.urlbox.io/

Exemple avec ScreenshotAPI :
```json
{
  "method": "GET",
  "url": "https://shot.screenshotapi.net/screenshot",
  "qs": {
    "token": "VOTRE_TOKEN",
    "url": "https://{{ $json.instanceUrl }}/lightning/r/Contact/{{ $json.Id }}/view",
    "output": "json",
    "file_type": "png",
    "wait_for_event": "load"
  }
}
```

#### Option 2 : Utiliser Puppeteer (self-hosted)

Déployez un service Puppeteer avec Docker :

```yaml
# Dans docker-compose.yml
puppeteer:
  image: browserless/chrome
  ports:
    - "3000:3000"
  environment:
    - MAX_CONCURRENT_SESSIONS=10
```

Puis utilisez un nœud HTTP Request vers ce service.

### Envoyer les Captures à l'IA

Pour que l'IA analyse visuellement les captures :

1. Ajoutez un nœud après **"Capture Screenshot"**
2. Encodez l'image en base64
3. Utilisez un modèle vision de LocalAI (ex: llava)

```json
{
  "model": "llava",
  "messages": [
    {
      "role": "user",
      "content": [
        {
          "type": "text",
          "text": "Analyse cette capture d'écran Salesforce et dis-moi si tout semble normal."
        },
        {
          "type": "image_url",
          "image_url": {
            "url": "data:image/png;base64,{{ $json.screenshot_base64 }}"
          }
        }
      ]
    }
  ]
}
```

### Sauvegarder dans une Base de Données

Le nœud **"Save Validation Log"** est désactivé par défaut. Pour l'activer :

1. Créez une table PostgreSQL :

```sql
CREATE TABLE validation_logs (
  id SERIAL PRIMARY KEY,
  contact_id VARCHAR(18) NOT NULL,
  contact_name VARCHAR(255),
  status VARCHAR(50),
  ai_decision TEXT,
  timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

2. Configurez les credentials PostgreSQL dans n8n
3. Activez le nœud (cliquez sur le toggle "disabled")

### Ajouter des Notifications Slack

Ajoutez un nœud Slack après **"Check If Valid"** pour envoyer des notifications :

1. Ajoutez un nœud **"Slack"**
2. Configurez les credentials Slack
3. Message template :

```
{{ $json.is_valid ? '✅' : '🚨' }} Test Salesforce
Contact: {{ $node['Query Salesforce Contacts'].json.Name }}
Statut: {{ $json.status }}
Décision IA: {{ $json.ai_decision }}
```

## Résolution de Problèmes

### Erreur : "Salesforce OAuth failed"

**Solution** :
1. Vérifiez que votre Connected App est bien configurée
2. Vérifiez que l'URL de callback est correcte
3. Reconnectez votre compte Salesforce dans n8n

### Erreur : "LocalAI not responding"

**Solution** :
1. Vérifiez que LocalAI est démarré : `docker compose ps`
2. Testez l'API LocalAI : `curl http://localhost:8080/v1/models`
3. Vérifiez les logs : `docker compose logs localai`

### L'IA ne détecte pas les problèmes

**Solution** :
1. Vérifiez la température (0.3 recommandé pour validation)
2. Améliorez le prompt système avec des exemples
3. Augmentez le nombre de tokens max (200 → 500)

### Pas d'email reçu

**Solution** :
1. Vérifiez les credentials SMTP
2. Testez le nœud "Send Alert Email" individuellement
3. Vérifiez vos spams
4. Vérifiez que `is_valid = false` pour déclencher l'email

### Le workflow est lent

**Optimisations** :
1. Réduisez le LIMIT dans la requête Salesforce
2. Désactivez la capture d'écran si non utilisée
3. Utilisez un modèle LocalAI plus petit (mistral-7b → mistral-3b)
4. Activez le cache dans LocalAI

## Exemples de Cas d'Usage

### 1. Validation de Leads

```sql
SELECT Id, Name, Email, Phone, Company, Status
FROM Lead
WHERE CreatedDate = TODAY
```

Critères IA :
- Email professionnel valide
- Téléphone au format international
- Nom de société renseigné
- Pas de spam évident

### 2. Contrôle Qualité Opportunités

```sql
SELECT Id, Name, Amount, StageName, CloseDate, AccountId
FROM Opportunity
WHERE LastModifiedDate = TODAY AND IsClosed = false
```

Critères IA :
- Montant cohérent avec le stage
- Date de clôture réaliste
- Compte parent associé
- Stage progressif (pas de saut)

### 3. Audit des Comptes

```sql
SELECT Id, Name, BillingCountry, BillingCity, Industry, AnnualRevenue
FROM Account
WHERE LastModifiedDate = THIS_WEEK
```

Critères IA :
- Adresse complète et cohérente
- Industrie renseignée
- Revenu cohérent avec l'industrie
- Pas de doublons potentiels

## Sécurité et Bonnes Pratiques

### ✅ À FAIRE

- Utilisez des credentials OAuth2 (jamais de mot de passe en dur)
- Limitez les permissions Salesforce au minimum nécessaire
- Activez l'authentification sur le webhook
- Chiffrez les logs si données sensibles
- Sauvegardez régulièrement les workflows n8n
- Testez d'abord sur un Sandbox Salesforce

### ❌ À NE PAS FAIRE

- Ne commitez jamais les credentials dans Git
- N'exposez pas le webhook publiquement sans auth
- Ne traitez pas trop de données en une fois (risque API limit)
- N'envoyez pas de données sensibles à une IA externe

## Maintenance

### Mise à Jour du Modèle LocalAI

```bash
# Télécharger un nouveau modèle
docker compose exec localai curl http://localhost:8080/models/apply \
  -X POST -H "Content-Type: application/json" \
  -d '{"id": "mistral-7b-instruct-v0.2"}'

# Mettre à jour le workflow pour utiliser le nouveau modèle
# Éditez le nœud "AI Validation with LocalAI"
# Changez "model": "mistral-7b-instruct-v0.2"
```

### Nettoyage des Logs

```sql
-- Supprimer les logs de validation de plus de 30 jours
DELETE FROM validation_logs
WHERE timestamp < NOW() - INTERVAL '30 days';
```

### Monitoring

Configurez des alertes si :
- Le workflow échoue 3 fois de suite
- Plus de 50% des contacts sont invalides
- L'IA ne répond plus

## Évolutions Possibles

- [ ] Ajout d'un dashboard de visualisation
- [ ] Machine Learning pour améliorer la détection
- [ ] Validation de fichiers joints (PDFs, images)
- [ ] Intégration avec Jira pour tickets automatiques
- [ ] Tests A/B de différents prompts IA
- [ ] Multi-tenancy (plusieurs orgs Salesforce)
- [ ] Validation en temps réel (trigger Salesforce)
- [ ] Rapport hebdomadaire automatique

## Support

Pour toute question ou problème :

1. Consultez la [documentation n8n](https://docs.n8n.io)
2. Consultez la [documentation LocalAI](https://localai.io)
3. Vérifiez les [issues GitHub](https://github.com/votre-repo/issues)

## Licence

MIT License - Libre d'utilisation et de modification

---

**Créé avec ❤️ par Claude AI pour n8n-LocalAI**
