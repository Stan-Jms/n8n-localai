# Guide de Démarrage Rapide - Workflow Salesforce AI Testing

## 🎯 Objectif

Ce workflow automatise la validation de vos données Salesforce en utilisant l'intelligence artificielle pour détecter les anomalies et vous alerter uniquement en cas de problème.

## ⚡ Installation en 5 Minutes

### Étape 1 : Démarrer n8n et LocalAI

```bash
cd n8n-localai
docker compose up -d
```

Attendez 2-3 minutes que les services démarrent.

### Étape 2 : Accéder à n8n

Ouvrez votre navigateur : **http://localhost:5678**

Créez votre compte n8n (première fois uniquement).

### Étape 3 : Importer le Workflow

1. Cliquez sur **"Workflows"** (menu de gauche)
2. Cliquez sur **"Import from File"** (bouton en haut)
3. Sélectionnez le fichier : `workflows/salesforce-ai-testing-workflow.json`
4. Cliquez sur **"Import"**

✅ Le workflow est maintenant importé !

### Étape 4 : Configurer Salesforce (5 min)

#### A. Créer une Connected App dans Salesforce

1. Connectez-vous à **Salesforce**
2. Allez dans **Setup** (⚙️ en haut à droite)
3. Dans la recherche rapide, tapez **"App Manager"**
4. Cliquez sur **"New Connected App"**
5. Remplissez :
   - **Connected App Name** : `n8n Integration`
   - **Contact Email** : votre email
6. Cochez **"Enable OAuth Settings"**
7. **Callback URL** : `http://localhost:5678/rest/oauth2-credential/callback`
8. **Selected OAuth Scopes** - Ajoutez :
   - Access and manage your data (api)
   - Perform requests on your behalf at any time (refresh_token, offline_access)
9. **Save** et attendez 2-10 minutes
10. Cliquez sur **"Manage Consumer Details"**
11. **Notez le Consumer Key et Consumer Secret** (vous en aurez besoin)

#### B. Connecter n8n à Salesforce

1. Dans n8n, cliquez sur le nœud **"Query Salesforce Contacts"**
2. Cliquez sur **"Credential to connect with"**
3. **Create New** > **Salesforce OAuth2 API**
4. Remplissez :
   - **Environment Type** : Production (ou Sandbox si vous testez)
   - **Client ID** : Votre Consumer Key
   - **Client Secret** : Votre Consumer Secret
5. Cliquez sur **"Connect my account"**
6. **Autorisez l'accès** dans la fenêtre Salesforce qui s'ouvre
7. **Save**

✅ Salesforce est connecté !

### Étape 5 : Configurer les Alertes Email (3 min)

#### Pour Gmail :

1. Créez un **mot de passe d'application** :
   - Allez sur https://myaccount.google.com/apppasswords
   - Créez un nouveau mot de passe pour "n8n"
   - **Copiez le mot de passe** généré

2. Dans n8n, cliquez sur le nœud **"Send Alert Email"**
3. Cliquez sur **"Credential to connect with"**
4. **Create New** > **SMTP**
5. Remplissez :
   - **Host** : `smtp.gmail.com`
   - **Port** : `587`
   - **User** : votre adresse Gmail
   - **Password** : le mot de passe d'application créé
   - **SSL/TLS** : Activé
6. **Save**

7. **IMPORTANT** - Modifiez les adresses email :
   - Cliquez sur le nœud **"Send Alert Email"**
   - Changez **"fromEmail"** : votre email d'envoi
   - Changez **"toEmail"** : votre email de réception des alertes

✅ Les emails sont configurés !

### Étape 6 : Tester le Workflow

1. Cliquez sur **"Save"** (en haut à droite)
2. Cliquez sur **"Execute Workflow"** (bouton de test)
3. Observez l'exécution de chaque nœud
4. Vérifiez les résultats

✅ Votre premier test est terminé !

### Étape 7 : Activer le Workflow

1. Activez le toggle **"Active"** en haut à droite
2. Le workflow s'exécutera automatiquement toutes les 6 heures

✅ Le workflow est maintenant actif !

## 🎨 Personnalisation Rapide

### Changer la Requête Salesforce

Cliquez sur **"Query Salesforce Contacts"** et modifiez le champ **"query"** :

```sql
-- Opportunités ouvertes
SELECT Id, Name, Amount, StageName, CloseDate
FROM Opportunity
WHERE IsClosed = false AND CreatedDate = THIS_WEEK

-- Leads non contactés
SELECT Id, Name, Email, Phone, Company
FROM Lead
WHERE Status = 'Open - Not Contacted'

-- Comptes modifiés aujourd'hui
SELECT Id, Name, BillingCity, Industry
FROM Account
WHERE LastModifiedDate = TODAY
```

### Changer la Fréquence d'Exécution

Cliquez sur **"Schedule Trigger"** :

- **Toutes les heures** : Hours Interval = 1
- **Toutes les 4 heures** : Hours Interval = 4
- **Une fois par jour à 9h** : Mode Cron = `0 9 * * *`
- **Tous les jours ouvrés à 8h** : Mode Cron = `0 8 * * 1-5`

### Personnaliser les Critères de Validation

Cliquez sur **"Prepare AI Context"** et modifiez le texte :

```
Vérifie que:
1. [Votre critère 1]
2. [Votre critère 2]
3. [Votre critère 3]
```

## 📊 Comprendre les Résultats

### ✅ Validation Réussie

L'IA a analysé les données et tout est OK.

→ **Aucun email envoyé**
→ Log visible dans n8n (Executions)

### ❌ Problème Détecté

L'IA a détecté une anomalie.

→ **Email d'alerte envoyé**
→ Contient les détails du problème
→ Lien direct vers Salesforce

## 🔍 Exemple d'Email d'Alerte

```
Sujet : 🚨 Intervention requise - Contact Salesforce invalide

Contact Salesforce nécessitant votre attention:

• Nom: John Doe
• Email: johndoe (invalide)
• Téléphone: Non renseigné
• ID Salesforce: 003XXXXXXXXXX

Analyse de l'IA:
INVALIDE: L'email n'est pas au bon format (manque @domaine.com)
et le téléphone est manquant alors qu'il est obligatoire.

[Voir dans Salesforce]
```

## 🚨 Résolution de Problèmes

### "Salesforce OAuth failed"

**Solution** :
1. Vérifiez que votre Connected App est active (attendre 2-10 min après création)
2. Vérifiez l'URL de callback : `http://localhost:5678/rest/oauth2-credential/callback`
3. Reconnectez votre compte dans n8n

### "LocalAI not responding"

**Solution** :
```bash
# Vérifier que LocalAI tourne
docker compose ps

# Redémarrer si nécessaire
docker compose restart localai

# Attendre 30 secondes puis retester
```

### "No email received"

**Solution** :
1. Vérifiez vos **spams/indésirables**
2. Testez le nœud "Send Alert Email" individuellement
3. Vérifiez que les credentials SMTP sont corrects
4. Pour Gmail : vérifiez que vous utilisez un mot de passe d'application (pas votre mot de passe normal)

### "SOQL error"

**Solution** :
1. Testez votre requête SOQL dans Salesforce Developer Console
2. Vérifiez que les champs existent dans votre org
3. Vérifiez les permissions sur les objets

## 📚 Aller Plus Loin

### Documentation Complète

Pour une configuration avancée, consultez :
- `workflows/SALESFORCE-AI-TESTING-README.md` - Documentation détaillée
- `workflows/salesforce-config-example.json` - Toutes les options de configuration

### Cas d'Usage Avancés

#### Validation Visuelle avec Screenshots

Ajoutez un service de capture d'écran :

```bash
# Ajouter au docker-compose.yml
puppeteer:
  image: browserless/chrome
  ports:
    - "3000:3000"
```

Configurez le nœud **"Capture Screenshot"** pour pointer vers ce service.

#### Envoyer vers Slack

1. Ajoutez un nœud **"Slack"** après "Check If Valid"
2. Configurez le webhook Slack
3. Connectez à la branche "INVALIDE"

#### Sauvegarder dans une Base de Données

1. Activez le nœud **"Save Validation Log"** (actuellement désactivé)
2. Configurez PostgreSQL credentials
3. Créez la table (voir documentation complète)

## 💡 Conseils Pro

### Tester d'Abord sur Sandbox

Utilisez un Salesforce Sandbox pour vos premiers tests :
- Environment Type = **Sandbox**
- URL = `https://test.salesforce.com`

### Commencer Petit

Commencez avec :
- LIMIT 5 dans vos requêtes
- Exécution manuelle uniquement
- Puis augmentez progressivement

### Surveiller les Quotas API

Salesforce limite les appels API. Pour économiser :
- N'exécutez pas trop souvent (max 1x/heure)
- Limitez le nombre de résultats (LIMIT 10-50)
- Utilisez des requêtes WHERE précises

### Améliorer la Précision de l'IA

Pour une meilleure détection :
1. Donnez des exemples dans le prompt
2. Baissez la température (0.1 au lieu de 0.3)
3. Soyez spécifique dans vos critères

## 🎉 Félicitations !

Votre workflow de validation Salesforce avec IA est maintenant opérationnel !

**Prochaines étapes suggérées :**
1. ✅ Testez avec quelques enregistrements
2. ✅ Ajustez les critères de validation selon vos besoins
3. ✅ Configurez la fréquence d'exécution
4. ✅ Invitez votre équipe à recevoir les alertes
5. ✅ Consultez la documentation complète pour aller plus loin

## 🆘 Besoin d'Aide ?

- **Documentation n8n** : https://docs.n8n.io
- **Documentation LocalAI** : https://localai.io
- **Forum n8n** : https://community.n8n.io
- **Documentation complète** : `workflows/SALESFORCE-AI-TESTING-README.md`

---

**Créé avec ❤️ par Claude AI**
Version 1.0 - Janvier 2025
